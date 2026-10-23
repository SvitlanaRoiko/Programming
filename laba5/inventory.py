# Логіка інвентарів: додавання, видалення, показ

def add_item(inventory, item_name, slot_limit, stack_limit):
    """Додає 1 предмет у інвентар. True — вдалося, False — немає місця."""
    for slot in inventory:
        if slot["name"] == item_name and slot["quantity"] < stack_limit:
            slot["quantity"] += 1
            return True

    if len(inventory) < slot_limit:
        inventory.append({"name": item_name, "quantity": 1})
        return True

    print(f"Немає місця для: {item_name}!")
    return False


def remove_item(inventory, item_name):
    """Забирає 1 предмет з інвентаря. True — вдалося, False — немає такого."""
    for slot in inventory:
        if slot["name"] == item_name:
            slot["quantity"] -= 1
            if slot["quantity"] == 0:
                inventory.remove(slot)  # слот порожній — видаляємо його
            return True
    return False


def has_item(inventory, item_name):
    """Перевіряє, чи є предмет у інвентарі."""
    for slot in inventory:
        if slot["name"] == item_name:
            return True
    return False


def show_inventory(inventory, title):
    """Красиво виводить інвентар у консоль."""
    print(f"\n--- {title} ---")
    if not inventory:
        print("(порожньо)")
        return
    for index, slot in enumerate(inventory, start=1):
        print(f"{index}. {slot['name']} x{slot['quantity']}")