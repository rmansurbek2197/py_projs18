class Iterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        raise StopIteration


class LazyEvaluator:
    def __init__(self):
        self.evaluated = False
        self.value = None

    def evaluate(self, expr):
        self.value = expr()
        self.evaluated = True

    def get_value(self):
        if not self.evaluated:
            raise ValueError("Not evaluated")
        return self.value


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def main():
    lazy_eval = LazyEvaluator()
    lazy_eval.evaluate(lambda: add(2, 3))
    print(lazy_eval.get_value())

    numbers = [1, 2, 3, 4, 5]
    iterator = Iterator(numbers)
    for num in iterator:
        print(num)

    lazy_eval.evaluate(lambda: multiply(4, 5))
    print(lazy_eval.get_value())

    numbers = [6, 7, 8, 9, 10]
    iterator = Iterator(numbers)
    for num in iterator:
        print(num)


if __name__ == "__main__":
    main()