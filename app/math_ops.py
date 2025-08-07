def power(x: int, y: int) -> int:
    return x ** y


def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("Fibonacci este definit doar pentru n >= 0")
    elif n == 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorialul nu este definit pentru numere negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
