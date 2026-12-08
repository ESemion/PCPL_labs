from lab_python_fp.gen_random import gen_random


class Unique(object):
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get('ignore_case', False)
        self.items = iter(items)
        self.seen = set()

    def __next__(self):
        for item in self.items:
            check_item = item.lower() if (self.ignore_case and isinstance(item, str)) else item
            if check_item not in self.seen:
                self.seen.add(check_item)
                return item
        raise StopIteration

    def __iter__(self):
        return self


if __name__ == '__main__':
    data_nums = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print("Список чисел:", list(Unique(data_nums)))

    data_gen = gen_random(10, 1, 3)
    print("Генератор случайных чисел:", list(Unique(data_gen)))

    data_str = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print("Строки (ignore_case=False):", list(Unique(data_str)))
    print("Строки (ignore_case=True):", list(Unique(data_str, ignore_case=True)))
