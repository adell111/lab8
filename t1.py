def is_prime(n: int) -> bool:
    """Проверяет, является ли число простым."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1): # Перебор до корня из числа
        if n % i == 0:
            return False
    return True


number = int(input("Введите число: "))
if is_prime(number):
    print(f"Число {number} — простое.")
else:
    print(f"Число {number} — не простое.")
