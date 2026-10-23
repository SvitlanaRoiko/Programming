# Пул з 50 зілль і створення (крафт) зілля

def create_potion_pool():
    """Створює список із 50 різних зілль з цінами."""
    potion_types = ["Зілля здоров'я", "Зілля мани", "Зілля сили",
                    "Зілля швидкості", "Зілля захисту", "Зілля удачі",
                    "Зілля хитрощі", "Зілля витривалості", "Зілля прозорості",
                    "Зілля вогню"]
    strength_levels = ["Слабке", "Звичайне", "Сильне", "Епічне", "Легендарне"]
    potion_pool = []
    for potion_type in potion_types:
        for strength_level in strength_levels:
            potion_pool.append({
                "name": f"{strength_level} {potion_type}",
                "price": (strength_levels.index(strength_level) + 1) * 10
            })
    return potion_pool[:50]


def show_potion_pool(potion_pool):
    """Показує список усіх зілль, які можна варити, з цінами."""
    print("\n--- Рецепти зілль ---")
    for index, potion in enumerate(potion_pool, start=1):
        print(f"{index}. {potion['name']} (ціна продажу: {potion['price']} золота)")