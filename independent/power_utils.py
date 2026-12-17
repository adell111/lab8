"""Функции возведения числа в степень."""
import timeit


def power_recursive(base: float, exp: int) -> float:
    """Возводит число base в целую степень exp рекурсивно."""
    if exp == 0:
        return 1
    if exp < 0:
        return 1 / power_recursive(base, -exp)
    return base * power_recursive(base, exp - 1)


def power_iterative(base: float, exp: int) -> float:
    """Возводит число base в целую степень exp с помощью цикла."""
    if exp < 0:
        base, exp = 1 / base, -exp
    result = 1
    for _ in range(exp):
        result *= base
    return result

# Сравнение (делал AI, я просмотрел)
def compare_power(base: float = 2, exp: int = 200, number: int = 10000) -> None:
    """Сравнивает производительность трёх способов возведения в степень."""
    t_rec = timeit.timeit(lambda: power_recursive(base, exp), number=number)
    t_iter = timeit.timeit(lambda: power_iterative(base, exp), number=number)
    t_builtin = timeit.timeit(lambda: base ** exp, number=number)
    print(f"Сравнение для base={base}, exp={exp} ({number} вызовов):")
    print(f"Рекурсивная функция: {t_rec:.4f} с")
    print(f"Итеративная функция: {t_iter:.4f} с")
    print(f"Встроенная **:       {t_builtin:.4f} с")
    equal = (
        power_recursive(base, exp) == power_iterative(base, exp) == base ** exp
    )
    print(f"Результаты совпадают: {equal}")


if __name__ == "__main__":
    compare_power()
