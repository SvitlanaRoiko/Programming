# Створення пулу з 200 інгредієнтів і щоденна видача 5 штук
import random
from constants import INGREDIENTS_PER_DAY, INGREDIENT_POOL_SIZE


def create_ingredient_pool():
    """Створює список із 200 різних інгредієнтів."""
    base_words = ["Трава", "Корінь", "Квітка", "Гриб", "Ягода",
                  "Лист", "Насіння", "Кора"]
    color_words = ["Червоний", "Синій", "Зелений", "Чорний", "Білий"]
    ingredient_pool = []
    for base_word in base_words:
        for color_word in color_words:
            for number in range(5):
                ingredient_pool.append(f"{color_word} {base_word} {number}")
    return ingredient_pool[:INGREDIENT_POOL_SIZE]


def get_daily_ingredients(ingredient_pool):
    """Випадково обирає 5 інгредієнтів із пулу."""
    return random.sample(ingredient_pool, INGREDIENTS_PER_DAY)