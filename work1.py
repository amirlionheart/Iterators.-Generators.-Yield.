class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.outer = 0
        self.inner = 0

    def __iter__(self):
        # Обнуляем счётчики, чтобы итератор можно было использовать повторно в новых for/tuple/list(...)
        self.outer = 0
        self.inner = 0
        return self

    def __next__(self):
        # Продолжаем, пока не пройдём все внешние списки
        while self.outer < len(self.list_of_list):
            current = self.list_of_list[self.outer]
            # Если текущий вложенный список не пуст и есть элементы — возвращаем следующий
            if self.inner < len(current):
                item = current[self.inner]
                self.inner += 1
                return item
            # Иначе переходим к следующему вложенному списку и обнуляем внутренний индекс
            self.outer += 1
            self.inner = 0
        # Если внешние списки закончились — сигнализируем об окончании итерации
        raise StopIteration


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
    print("test passed")