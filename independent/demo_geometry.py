"""Демонстрация работы модуля geometry."""
import geometry

print(f"Площадь круга (R=5, pi=math.pi): {geometry.circle_area(5):.4f}")
print(f"Площадь круга (R=5, pi=3.14):    {geometry.circle_area(5, 3.14):.4f}")
print(f"Площадь прямоугольника (4 x 6):  {geometry.rectangle_area(4, 6)}")
print(f"Площадь треугольника (3, 4, 5):  {geometry.triangle_area(3, 4, 5)}")
