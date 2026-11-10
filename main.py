"""Practice 4 vvpd"""
import numpy as np
import random

array_2d = None
rows = 0
cols = 0

def input_size():
    # введение размера массива пользователем
    global rows, cols
    try:
        rows = int(input("Введите количество строк (высота): "))
        cols = int(input("Введите количество столбцов (высота): "))
        if rows <= 0 or cols <= 0:
            rows, cols = 0, 0
        else:
            print(f"Размер массива установлен: {rows}×{cols}")
    except ValueError:
        print("Ошибка: введите целые числа.")


def create_manual():
    # создание массива вручную
    global array_2d, rows, cols
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return

    array_2d = np.zeros((rows, cols), dtype=int)
    print("Введите элементы массива:")
    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    val = int(input(f"Элемент [{i}][{j}]: "))
                    array_2d[i][j] = val
                    break
                except ValueError:
                    print("Введите целое число.")
    print("Массив успешно создан.")


def create_auto():
    # создание массива автоматически
    global array_2d, rows, cols
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return
    array_2d = np.random.randint(0,101, size=(rows, cols))
    print("Массив успешно создан случайными числами от 0 до 100.")


def create_backwards():
    # создание массива вручную
    global array_2d, rows, cols  # why we are using global to rows and cols?
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return

    array_2d = np.zeros((rows, cols), dtype=int)
    print("Введите элементы массива:")
    for i in range(rows-1,-1,-1):
        for j in range(cols-1,-1,-1):
            while True:
                try:
                    val = int(input(f"Элемент [{i}][{j}]: "))
                    array_2d[i][j] = val
                    break
                except ValueError:
                    print("Введите целое число.")
    print("Массив успешно создан в обратном порядке.")


def view_array():
    global array_2d
    if array_2d is None:
        print("Массив еще не создан")
    else:
        print("Текущий массив:")
        print(array_2d)


def func_13():
    # функция находит среднее арифметическое каждого из столбцов
    global array_2d
    if array_2d is None:
        print("Массив еще не создан")
        return
    print("\n---- Задание 13: среднее арифметическое каждого из столбцов ----")
    column_means = np.mean(array_2d, axis=0)
    for i, mean_val in enumerate(column_means):
        print(f"Столбец {i}: {mean_val: .2f}")


def func_14():
    global array_2d
    if array_2d is None:
        print("Массив еще не создан")
        return
    print("\n---- Задание 14: деления элементов массива на ее больший по модулю элемент ----")

    max_abs_element = np.max(np.abs(array_2d))
    if max_abs_element == 0:
        print("Все элементы равны 0. Деление невозможно")
        return
    print(f"Максимальный по модулю элемент: {max_abs_element}")

    new_array = array_2d / max_abs_element
    print("Новый массив:")
    print(np.round(new_array, 2))


def func_18():
    global array_2d
    if array_2d is None:
        print("Массив еще не создан")
        return
    print("\n---- Задание 18: поменять местами первую и последнюю строку местами ----")

    array_2d[[0, -1]] = array_2d[[-1, 0]]
    print(array_2d)


def func_20():
    global array_2d
    if array_2d is None:
        print("Массив еще не создан")
        return
    print("\n---- Задание 20: найти строку с наибольшей суммой элементов ----")

    max_sum = 0
    max_row_index = 0

    for i in range(rows):
        current_sum = 0
        for j in range(cols):
            current_sum += array_2d[i][j]
        if current_sum > max_sum:
            max_sum = current_sum
            max_row_index = i

    print(f"У строки {max_row_index + 1} наибольшая сумма элементов: {max_sum}")


def func_25():
    global array_2d
    if array_2d is None:
        print("Массив еще не создан")
        return
    print("\n---- Задание 25: Найти строку с максимальным среднеарифметическим значением ----")

    max_sum = -float("inf")
    max_row_index = 0

    for i in range(rows):
        current_sum = 0
        for j in range(cols):
            current_sum += array_2d[i][j]
        if current_sum > max_sum:
            max_sum = current_sum/cols
            max_row_index = i

    print(f"Строка {max_row_index + 1} с максимальным среднеарифметическим значением: {max_sum: .2f}")


def functions_menu():
    while True:
        print("а) Задание 13: среднее арифметическое каждого из столбцов")
        print("б) Задание 14: деления элементов массива на ее больший по модулю элемент")
        print("в) Задание 18: поменять местами первую и последнюю строку местами")
        print("г) Задание 20: найти строку с наибольшей суммой элементов")
        print("д) Задание 25: Найти строку с максимальным среднеарифметическим значением")
        print("е) Назад")

        choice = input("\nВыберете пункт (а-е): \n").lower()

        if choice == "a": func_13()
        elif choice == "б": func_14()
        elif choice == "в": func_18()
        elif choice == "г": func_20()
        elif choice == "д": func_25()
        elif choice == "е": break
        else: print("Неверный ввод")


def main():
    while True:
        print("\n---- Главное меню ----\n")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("\nВыберете пункт (1-5): \n")

        if choice == "1":
            input_size()
        elif choice == "2":
            print("\n Создание массива")
            print("1. Вручную")
            print("2. Автоматически")
            print("3. Обратное заполнение")
            sub_choice = input("\nВыберете пункт (1-3): \n")
            if sub_choice == "1": create_manual()
            elif sub_choice == "2": create_auto()
            elif sub_choice == "3": create_backwards()
            else: print("Неверный ввод")
        elif choice == "3":
            view_array()
        elif choice == "4":
            functions_menu()
        elif choice == "5":
            break
        else:
            print("Неверный ввод")


if __name__ == "__main__":
    main()