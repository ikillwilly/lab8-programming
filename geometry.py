import math

def circle_area(r, pi=math.pi):
    if r <= 0:
        raise ValueError("Радиус должен быть положительным")
    if pi <= 0:
        raise ValueError("Число Пи должно быть положительным")
    return pi * r ** 2

def rectangle_area(a, b=1):
    if a <= 0 or b <= 0:
        raise ValueError("Стороны прямоугольника должны быть положительными")
    return a * b

def triangle_area(a, height=1):
    if a <= 0 or height <= 0:
        raise ValueError("Основание и высота должны быть положительными")
    return (a * height) / 2