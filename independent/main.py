"""Меню для вызова функций из заданий 1 и 2."""
import geometry
import power_utils

MENU = """Выберите действие:
1 — площадь круга          4 — степень (рекурсивно)
2 — площадь прямоугольника 5 — степень (итеративно)
3 — площадь треугольника   6 — степень (**)
7 — сравнение производительности
0 — выход"""


def run_choice(choice: str) -> None:
    """Выполняет действие, выбранное в меню."""
    if choice == "1":
        radius = float(input("Введите радиус: "))
        pi = input("Введите точность pi (Enter — math.pi): ")
        if pi:
            area = geometry.circle_area(radius, float(pi))
        else:
            area = geometry.circle_area(radius)
        print(f"Площадь круга: {area:.4f}")
    elif choice == "2":
        length = float(input("Введите длину: "))
        width = float(input("Введите ширину: "))
        print(f"Площадь прямоугольника: {geometry.rectangle_area(length, width)}")
    elif choice == "3":
        a = float(input("Введите сторону a: "))
        b = float(input("Введите сторону b: "))
        c = float(input("Введите сторону c: "))
        print(f"Площадь треугольника: {geometry.triangle_area(a, b, c):.4f}")
    elif choice == "7":
        power_utils.compare_power()
    else:
        base = float(input("Введите основание: "))
        exp = int(input("Введите целую степень: "))
        if choice == "4":
            print(f"Результат: {power_utils.power_recursive(base, exp)}")
        elif choice == "5":
            print(f"Результат: {power_utils.power_iterative(base, exp)}")
        else:
            print(f"Результат: {base ** exp}")


def main() -> None:
    """Запускает главное меню программы."""
    while True:
        print(MENU)
        choice = input("Ваш выбор: ").strip()
        if choice == "0":
            print("Выход из программы.")
            break
        if choice in ("1", "2", "3", "4", "5", "6", "7"):
            run_choice(choice)
        else:
            print("Неверный пункт меню.")
        print()


if __name__ == "__main__":
    main()
