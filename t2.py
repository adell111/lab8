def factorial(n: int) -> int:
    """Вычисляет факториал числа n через рекурсию."""
    if n < 0:
        raise ValueError("Факториал определён только для неотрицательных чисел")
    if n <= 1: # Базовый случай
        return 1
    return n * factorial(n - 1)

number = int(input("Введите число: "))
print(f"{number}! = {factorial(number)}")
