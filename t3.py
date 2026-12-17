import math_utils

print(f"Сложение: 10 + 5 = {math_utils.add(10, 5)}")
print(f"Вычитание: 10 - 5 = {math_utils.subtract(10, 5)}")
print(f"Умножение: 10 * 5 = {math_utils.multiply(10, 5)}")
print(f"Деление: 10 / 2 = {math_utils.divide(10, 2)}")
print(f"Степень: 2 ** 10 = {math_utils.power(2, 10)}")

# Обработка деления на ноль
try:
    print(math_utils.divide(10, 0))
except ZeroDivisionError as e:
    print(f"Ошибка: {e}")
