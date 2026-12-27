from unittest import TestCase

from algopack.queue import Queue
from algopack.errors import EmptyQueueError


class TestQueue(TestCase):
    """
    Тестирование очереди.
    """

    def test_empty(self):
        """
        Проверяет работу пустой очереди.
        """

        q = Queue()

        # Пустая очередь должна возвращать False.
        self.assertFalse(q)

        # Проверяем исключения при попытке
        # получить элемент пустой очереди.
        self.assertRaises(
            EmptyQueueError,
            q.peek
        )

        self.assertRaises(
            EmptyQueueError,
            q.dequeue
        )

    def test_growth(self):
        """
        Проверяет кольцевой переход,
        расширение буфера и порядок FIFO.
        """

        q = Queue()

        # Заполняем начальный буфер.
        for i in range(4):
            q.enqueue(i)

        # Освобождаем первую ячейку.
        self.assertEqual(q.dequeue(), 0)

        # Первый элемент попадёт в начало буфера.
        # Второй вызовет расширение.
        for i in (4, 5):
            q.enqueue(i)

        # Проверяем первый элемент.
        self.assertEqual(q.peek(), 1)

        # Проверяем размер очереди.
        self.assertEqual(len(q), 5)

        # Проверяем порядок извлечения элементов.
        self.assertEqual(
            [q.dequeue() for _ in range(5)],
            [1, 2, 3, 4, 5]
        )

        # После извлечения всех элементов очередь пуста.
        self.assertFalse(q)