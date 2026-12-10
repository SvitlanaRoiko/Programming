import functools


def decrement(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, (int, float)) and not isinstance(result, bool):
            return result - 1
        raise TypeError("Функція має повертати число (int або float), "
                        f"отримано: {type(result).__name__}")
    return wrapper