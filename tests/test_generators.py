from unittest import TestCase

from algopack.generators import KINDS, generate


class TestGenerators(TestCase):
    """
    Тестирование генераторов входных данных.
    """

    def test_seed(self):
        """
        Проверяет воспроизводимость генерации.
        """

        for kind in KINDS:

            a = generate(kind, 100, 7)

            # Одинаковый seed должен давать
            # одинаковый результат.
            self.assertEqual(
                a,
                generate(kind, 100, 7)
            )

            # Проверяем количество элементов.
            self.assertEqual(len(a), 100)

            # Проверяем создание пустого списка.
            self.assertEqual(
                generate(kind, 0),
                []
            )

    def test_order(self):
        """
        Проверяет порядок элементов и дубликаты.
        """

        # Отсортированный список.
        self.assertEqual(
            generate("sorted", 3),
            [0, 1, 2]
        )

        # Обратный порядок.
        self.assertEqual(
            generate("reverse", 3),
            [2, 1, 0]
        )

        # Проверяем количество уникальных значений.
        self.assertLessEqual(
            len(set(generate("duplicates", 100))),
            5
        )