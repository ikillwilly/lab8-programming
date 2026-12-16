from arrays import search_array, sort_array, filter_array
from geometry import circle_area, rectangle_area, triangle_area
from power import pwr

while True:
    print("\n1. Поиск элемента")
    print("2. Сортировка массива")
    print("3. Фильтрация массива")
    print("4. Площадь круга")
    print("5. Площадь прямоугольника")
    print("6. Площадь треугольника")
    print("7. Возведение в степень")
    print("0. Выход")
    choice = input("Выберите действие: ")

    if choice == "1":
        numbers = [7, 3, 9, 1, 5, 8]
        element = int(input("Введите элемент для поиска: "))
        print(search_array(numbers, element))
    elif choice == "2":
        numbers = [7, 3, 9, 1, 5, 8]
        print(sort_array(numbers))
    elif choice == "3":
        numbers = [7, 3, 9, 1, 5, 8]
        print(filter_array(numbers, lambda x: x > 5))
    elif choice == "4":
        try:
            r = float(input("Введите радиус: "))
            print("Площадь круга:", circle_area(r))
        except ValueError as e:
            print("Ошибка:", e)
    elif choice == "5":
        try:
            a = float(input("Введите длину: "))
            b = float(input("Введите ширину: "))
            print("Площадь прямоугольника:", rectangle_area(a, b))
        except ValueError as e:
            print("Ошибка:", e)
    elif choice == "6":
        try:
            a = float(input("Введите основание: "))
            h = float(input("Введите высоту: "))
            print("Площадь треугольника:", triangle_area(a, h))
        except ValueError as e:
            print("Ошибка:", e)
    elif choice == "7":
        base = float(input("Введите число: "))
        exp = int(input("Введите степень: "))
        print(pwr(base, exp))
    elif choice == "0":
        break
    else:
        print("Неверный пункт меню")