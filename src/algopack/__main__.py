import argparse

from pathlib import Path

from .benchmark import run
from .report import save
from .fibonacci import iterative, recursive
from .queue import Queue
from .sorting import insertion, quick


def main() -> None:
    """
    Поддерживает два режима:
    1. Демонстрация алгоритмов.
    2. Измерение производительности.
    """

    # Создаём обработчик аргументов командной строки
    parser = argparse.ArgumentParser()

    # Добавляем флаг запуска benchmark
    parser.add_argument(
        "--benchmark",
        action="store_true"
    )

    # Считываем аргументы командной строки
    args = parser.parse_args()

    # Если пользователь запросил измерение времени
    if args.benchmark:

        # Определяем расположение отчёта
        path = Path("reports/benchmark.md")

        # Запускаем измерения и сохраняем результаты
        save(run(), path)

        # Выводим путь к сформированному отчёту
        print(path)

        return

    # Демонстрация вычисления чисел Фибоначчи
    print(iterative(10), recursive(10))

    # Тестовый список для сортировок
    data = [4, -1, 2, 4]

    # Демонстрация двух сортировок
    print(insertion(data), quick(data))

    # Создаём очередь целых чисел
    q = Queue[int]()

    # Добавляем элементы в очередь
    for x in data:
        q.enqueue(x)

    # Показываем первый элемент,извлекаем его и выводим оставшийся размер
    print(q.peek(), q.dequeue(), len(q))


# Выполняем main только при запуске модуля
if __name__ == "__main__":
    main()