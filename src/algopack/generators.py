from random import Random


# Кортеж поддерживаемых типов наборов
KINDS = (
    "random",
    "sorted",
    "reverse",
    "almost",
    "duplicates"
)


def generate(
    kind: str,
    n: int,
    seed: int = 42
) -> list[int]:
    """
    Создаёт набор входных данных
    kind — тип набора
    n — количество элементов
    seed — начальное значение генератора
    """

    # Размер списка не может быть отрицательным
    if n < 0:
        raise ValueError("Отрицательный размер")

    # Создаём независимый генератор случайных чисел
    rng = Random(seed)

    # Создаём исходный отсортированный список
    a = list(range(n))

    # Случайный порядок элементов
    if kind == "random":

        rng.shuffle(a)

    # Обратный порядок элементов
    elif kind == "reverse":

        a.reverse()

    # Почти отсортированный список
    elif kind == "almost":
        # Выполняем примерно 1% соседних обменов
        for _ in range(n // 100 or int(n > 1)):

            # Выбираем случайный индекс.
            i = rng.randrange(n - 1)

            # Меняем соседние элементы местами
            a[i], a[i + 1] = a[i + 1], a[i]

    # Список с большим количеством повторений
    elif kind == "duplicates":

        # Генерируем значения от 0 до 4
        return [rng.randrange(5) for _ in range(n)]

    # При kind == "sorted" исходный список уже находится в необходимом порядке
    elif kind != "sorted":
        raise ValueError("Неизвестный набор")
    return a