from unittest import TestCase

from algopack.sorting import insertion, quick


class TestSorting(TestCase):
    """
    Тестирование алгоритмов сортировки.
    """

    def test_lists(self):
        """
        Проверяет различные виды входных списков.
        """

        for f in (insertion, quick):

            for a in (
                [],
                [1],
                [1, 2, 3],
                [3, 2, 1],
                [3, -1, 3, 0]
            ):

                # Сохраняем исходное состояние.
                original = a.copy()

                # Выполняем сортировку.
                result = f(a)

                # Проверяем правильность результата.
                self.assertEqual(
                    result,
                    sorted(original)
                )

                # Проверяем сохранность исходного списка.
                self.assertEqual(a, original)

                # Проверяем, что создан новый объект.
                self.assertIsNot(a, result)

    def test_stability(self):
        """
        Проверяет стабильность сортировки
        и работу параметра key.
        """

        a = [
            ("A", 2),
            ("B", 1),
            ("C", 2),
            ("D", 1)
        ]

        for f in (insertion, quick):

            self.assertEqual(

                # Сортируем по второму элементу кортежа.
                f(a, key=lambda x: x[1]),

                # Относительный порядок одинаковых
                # ключей должен сохраниться.
                [a[1], a[3], a[0], a[2]]
            )

    def test_invalid(self):
        """
        Проверяет обработку неверных типов данных.
        """

        for f in (insertion, quick):

            # Передаём строку вместо списка.
            self.assertRaises(TypeError, f, "abc")

            # Передаём несравнимые элементы.
            self.assertRaises(TypeError, f, [1, "a"])