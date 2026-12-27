from unittest import TestCase

from algopack.fibonacci import iterative, recursive


class TestFib(TestCase):
    """
    Тестирование вычисления чисел Фибоначчи.
    """

    def test_values(self):
        """
        Проверяет первые семь чисел последовательности.
        """

        # Проверяем обе реализации.
        for f in (iterative, recursive):

            self.assertEqual(
                [f(i) for i in range(7)],
                [0, 1, 1, 2, 3, 5, 8]
            )

    def test_invalid(self):
        """
        Проверяет обработку некорректных аргументов.
        """

        for f in (iterative, recursive):

            # Отрицательное число.
            self.assertRaises(ValueError, f, -1)

            # Логическое значение.
            self.assertRaises(TypeError, f, True)

            # Вещественное число.
            self.assertRaises(TypeError, f, 1.5)