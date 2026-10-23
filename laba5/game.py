# Головний ігровий цикл з меню
from constants import (GOAL_GOLD_AMOUNT, INGREDIENT_SLOT_LIMIT,
                       INGREDIENT_STACK_LIMIT, INGREDIENTS_NEEDED_FOR_BREW,
                       MAXIMUM_DAYS, POTION_SLOT_LIMIT, POTION_STACK_LIMIT)
from ingredients import create_ingredient_pool, get_daily_ingredients
from inventory import (add_item, has_item, remove_item,
                       show_inventory)
from potions import create_potion_pool, show_potion_pool
from shop import sell_potions


def ask_for_number(message):
    """Просить ввести число, доки введуть правильно (try/except)."""
    while True:
        try:
            answer = int(input(message))
            return answer
        except ValueError:
            print("Помилка: потрібно ввести число, спробуйте ще раз.")


def ask_for_index(maximum_index):
    """Просить ввести номер пункту від 1 до maximum_index."""
    while True:
        number = ask_for_number("Введіть номер: ")
        if 1 <= number <= maximum_index:
            return number - 1  # повертаємо індекс списку (з 0)
        print(f"Будь ласка, введіть число від 1 до {maximum_index}.")


def brew_potion(player, potion_pool):
    """Крафт зілля: гравець вибирає рецепт і жертвує 2 інгредієнти."""
    show_potion_pool(potion_pool)
    chosen_index = ask_for_index(len(potion_pool))
    chosen_potion = potion_pool[chosen_index]

    # Перевіряємо, що інгредієнтів вистачає
    if len(player["ingredient_inventory"]) < INGREDIENTS_NEEDED_FOR_BREW:
        print("Недостатньо інгредієнтів (потрібно 2).")
        return

    # Гравець вибирає, які 2 інгредієнти спалити
    show_inventory(player["ingredient_inventory"], "Ваші інгредієнти")
    print(f"Оберіть {INGREDIENTS_NEEDED_FOR_BREW} інгредієнти для зілля:")
    consumed_ingredients = []
    for _ in range(INGREDIENTS_NEEDED_FOR_BREW):
        ingredient_index = ask_for_index(len(player["ingredient_inventory"]))
        ingredient_name = player["ingredient_inventory"][ingredient_index]["name"]
        consumed_ingredients.append(ingredient_name)

    # Видаляємо обрані інгредієнти
    for ingredient_name in consumed_ingredients:
        remove_item(player["ingredient_inventory"], ingredient_name)

    # Додаємо зілля у інвентар зілль
    success = add_item(player["potion_inventory"], chosen_potion["name"],
                       POTION_SLOT_LIMIT, POTION_STACK_LIMIT)
    if success:
        print(f"Зварено: {chosen_potion['name']}")
    else:
        print("Немає місця в інвентарі зілль! Інгредієнти втрачено...")


def show_day_menu():
    """Показує меню дій на день."""
    print("\nЩо бажаєте зробити?")
    print("1. Зварити зілля")
    print("2. Показати мої інгредієнти")
    print("3. Показати мої зілля")
    print("4. Завершити день (продати всі зілля)")


def start_game():
    player = {
        "gold": 0,
        "potion_inventory": [],       # максимум 10 слотів
        "ingredient_inventory": []    # максимум 25 слотів
    }
    ingredient_pool = create_ingredient_pool()
    potion_pool = create_potion_pool()

    print("=== ГРА «АЛХІМІК» ===")
    print(f"Заробіть {GOAL_GOLD_AMOUNT} золота за {MAXIMUM_DAYS} днів, щоб перемогти!")

    for day_number in range(1, MAXIMUM_DAYS + 1):
        print(f"\n========== ДЕНЬ {day_number} ==========")
        print("Ви отримали 5 інгредієнтів:")
        daily_ingredients = get_daily_ingredients(ingredient_pool)
        for ingredient in daily_ingredients:
            add_item(player["ingredient_inventory"], ingredient,
                     INGREDIENT_SLOT_LIMIT, INGREDIENT_STACK_LIMIT)
        show_inventory(player["ingredient_inventory"], "Ваші інгредієнти")

        # Меню дій — граємо, поки гравець не завершить день
        while True:
            show_day_menu()
            choice = ask_for_number("Ваш вибір: ")

            if choice == 1:
                brew_potion(player, potion_pool)
            elif choice == 2:
                show_inventory(player["ingredient_inventory"], "Ваші інгредієнти")
            elif choice == 3:
                show_inventory(player["potion_inventory"], "Ваші зілля")
            elif choice == 4:
                break  # виходимо з меню — день завершується
            else:
                print("Такого варіанта немає, спробуйте ще раз.")

        # Кінець дня: продаж зілль
        earned_gold = sell_potions(player["potion_inventory"], potion_pool)
        player["gold"] += earned_gold
        print(f"\nДень {day_number} завершено. Продано зілль на {earned_gold} золота.")
        print(f"Усього золота: {player['gold']}")

        # Перевірка перемоги
        if player["gold"] >= GOAL_GOLD_AMOUNT:
            print("\nВи заробили достатньо золота! ПЕРЕМОГА!")
            return

    # Якщо цикл закінчився — час вийшов
    print(f"\nМинуло {MAXIMUM_DAYS} днів. У вас {player['gold']} золота.")
    print("Вам не вдалося розбагатіти. ПОРАЗКА.")