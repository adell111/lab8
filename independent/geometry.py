"""Модуль вычисления площадей геометрических фигур."""
import math


def circle_area(radius: float, pi: float = math.pi) -> float:
    """Вычисляет площадь круга радиуса radius с заданной точностью pi."""
    return pi * radius ** 2


def rectangle_area(length: float, width: float) -> float:
    """Вычисляет площадь прямоугольника со сторонами length и width."""
    return length * width


def triangle_area(a: float, b: float, c: float) -> float:
    """Вычисляет площадь треугольника по трём сторонам (формула Герона)."""
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))
