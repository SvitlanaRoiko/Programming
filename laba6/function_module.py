from decorator import decrement


@decrement
def add(a, b):
    return a + b


@decrement
def multiply(a, b):
    return a * b


@decrement
def square(x):
    return x ** 2