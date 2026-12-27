from collections.abc import Callable
from typing import Any, TypeVar


# Обобщённый тип данных.Позволяет сортировать списки различных объектов.
T = TypeVar("T")


def _identity(x: T) -> T:
    #Используется как стандартное значение key.

    return x


def insertion(
    data: list[T],
    key: Callable[[T], Any] = _identity) -> list[T]:
    """
    Сортировка вставками.

    Возвращает новый отсортированный список.
    Исходный список не изменяется.

    При передаче объекта, который не является списком,
    или несравнимых ключей возникает TypeError.
    """

    # Проверяем тип входных данных.
    if not isinstance(data, list):
        raise TypeError("Ожидается список")

    # Создаём копию, чтобы сохранить исходный список.
    a = data.copy()

    # Первый элемент уже считается отсортированным.
    for i in range(1, len(a)):
        item = a[i]
        # Получаем значение для сравнения
        value = key(item)
        j = i
        # Сдвигаем вправо элементы, которые больше текущего
        while j > 0 and value < key(a[j - 1]):
            a[j] = a[j - 1]
            j -= 1
        # Вставляем элемент на найденную позицию
        a[j] = item

    return a

def quick(
    data: list[T],
    key: Callable[[T], Any] = _identity) -> list[T]:
    """
    Использует собственный стек для хранения
    ещё не обработанных частей списка.
    Возвращает новый список.
    Исходный список не изменяется.
    При неверном типе входа или несравнимых
    ключах возникает TypeError.
    """
    if not isinstance(data, list):
        raise TypeError("Ожидается список")
    result = []

    # Стек содержит пары:(часть списка, признак готовности).
    stack = [(data, False)]
    # Продолжает работу, пока стек не опустеет.
    while stack:
        # Извлекаем последнюю добавленную часть.
        part, ready = stack.pop()
        # Если часть уже готова или содержит меньше двух элементов, сортировать её не нужно.
        if ready or len(part) < 2:
            result.extend(part)
            continue

        # Выбираем опорный элемент из середины списка.
        pivot = key(part[len(part) // 2])

        # Создаём три группы элементов.
        left, equal, right = [], [], []

        # Распределяем элементы относительно опорного.
        for item in part:

            value = key(item)

            # Элементы меньше опорного.
            if value < pivot:
                left.append(item)
            # Элементы больше опорного.
            elif pivot < value:
                right.append(item)
            # Элементы с эквивалентными ключами.
            else:
                equal.append(item)

        # Стек работает по принципу LIFO.
        # Поэтому добавляем группы в обратном порядке.
        stack.extend([(right, False),(equal, True),(left, False)])
    return result