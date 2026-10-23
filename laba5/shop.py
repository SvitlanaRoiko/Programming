# Продаж усіх (або вибраних) зілль у кінці дня


def sell_potions(potion_inventory, potion_pool):
    """Продає всі зілля з інвентаря. Повертає кількість заробленого золота."""
    earned_gold = 0
    for slot in potion_inventory:
        # шукаємо ціну зілля в пулі
        for potion in potion_pool:
            if potion["name"] == slot["name"]:
                earned_gold += potion["price"] * slot["quantity"]
    potion_inventory.clear()  # інвентар спустошується після продажу
    return earned_gold