from function_module import add, multiply, square


def main():
    print("Математика — декремент.")
    print("-" * 50)

    tests = [
        (add, (5, 3), "5 + 3 - 1"),
        (add, (10, 20), "10 + 20 - 1"),
        (multiply, (4, 5), "4 * 5 - 1"),
        (square, (7), "7^2 - 1"),
        (square, (2.5), "2.5^2 - 1"),
    ]

    for func, args, label in tests:
        print(f"{label:>15} = {func(args) if not isinstance(args, tuple) else func(*args)}")

    # Перевірка обробки помилки (функція повертає не число)
    print("-" * 50)

    @__import__('decorator').decrement
    def bad():
        return "рядок"

    try:
        bad()
    except TypeError as e:
        print(f"Помилка оброблена коректно: {e}")


if __name__ == "__main__":
    main()