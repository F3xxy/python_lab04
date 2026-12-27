from typing import Generic, TypeVar, cast

from .errors import EmptyQueueError


# Обобщённый тип элементов очереди.
T = TypeVar("T")


class Queue(Generic[T]):
    """
    Очередь с принципом работы FIFO.
    Первый добавленный элемент извлекается первым.
    """

    def __init__(self) -> None:
    #Инициализирует пустую очередь

        # Создаём буфер на четыре элемента.
        self._buf: list[T | None] = [None] * 4

        # Индекс первого элемента очереди.
        self._head = 0

        # Количество фактически хранящихся элементов.
        self._size = 0

    def __len__(self) -> int:
        #Возвращает количество элементов очереди.
        return self._size

    def __bool__(self) -> bool:

        #Возвращает True, если очередь не пуста.
        return self._size > 0

    def _grow(self) -> None:
        """
        Увеличивает вместимость буфера в два раза.
        Сохраняет логический порядок элементов.
        """

        # Сохраняем ссылку на старый буфер.
        old = self._buf

        # Создаём новый буфер удвоенного размера.
        self._buf = [None] * (2 * len(old))

        # Переносим элементы в правильном порядке.
        for i in range(self._size):

            self._buf[i] = old[
                (self._head + i) % len(old)
            ]

        # После переноса очередь начинается с нулевого индекса.
        self._head = 0

    def enqueue(self, item: T) -> None:
        """
        Добавляет элемент в конец очереди.
        """

        # Если буфер заполнен, расширяем его.
        if self._size == len(self._buf):
            self._grow()

        # Вычисляем индекс для нового элемента.
        tail = (self._head + self._size) % len(self._buf)

        # Добавляем элемент в буфер.
        self._buf[tail] = item

        # Увеличиваем количество элементов
        self._size += 1

    def peek(self) -> T:
        """
        Возвращает первый элемент без удаления.
        """

        # Проверяем очередь на пустоту
        if not self:
            raise EmptyQueueError("Очередь пуста")

        # Сообщаем анализатору типов, что возвращаем элемент типа T
        return cast(T, self._buf[self._head])

    def dequeue(self) -> T:
        """
        Извлекает и возвращает первый элемент очереди.
        """

        # Получаем первый элемент
        item = self.peek()

        # Освобождаем ячейку от ссылки на объект.
        self._buf[self._head] = None

        # Перемещаем начало очереди.
        self._head = (self._head + 1) % len(self._buf)

        # Уменьшаем количество элементов.
        self._size -= 1

        return item