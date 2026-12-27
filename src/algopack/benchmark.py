from statistics import median
from time import perf_counter

from .generators import KINDS, generate
from .sorting import insertion, quick


def run(
    sizes=(100, 1000, 10000),
    repeats=5,
    seed=42):
    """
    Измеряет время выполнения сортировок.
    sizes — размеры входных списков.
    repeats — количество повторов.
    seed — начальное значение генератора.
    Возвращает результаты по одному через yield.
    """

    # По условию необходимо минимум пять повторов
    if repeats < 5:
        raise ValueError("Нужно минимум 5 повторов")

    # Перебираем размеры списков
    for n in sizes:

        # Перебираем типы тестовых наборов
        for kind in KINDS:

            # Генерация выполняется до начала измерений
            data = generate(kind, n, seed)

            # Получаем эталонный результат для проверки
            expected = sorted(data)

            # Здесь хранятся итоговые времена сортировок
            times = []

            # Поочерёдно проверяем обе сортировки
            for sort in (insertion, quick):

                # Времена отдельных повторов
                samples = []

                for _ in range(repeats):

                    # Каждый запуск получает отдельную копию
                    copy = data.copy()

                    # Запускаем секундомер
                    start = perf_counter()

                    # Выполняем сортировку
                    result = sort(copy)

                    # Вычисляем затраченное время
                    elapsed = perf_counter() - start

                    # Проверяем правильность результата
                    # после завершения измерения.
                    if result != expected:
                        raise AssertionError(sort.__name__)

                    # Переводим секунды в миллисекунды
                    samples.append(elapsed * 1000)

                # Вычисляем медианное время выполнения
                times.append(median(samples))

            # Возвращаем очередную строку отчёта
            yield n, kind, *times