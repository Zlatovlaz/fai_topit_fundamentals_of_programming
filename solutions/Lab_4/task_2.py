"""Задание 2. Собственный повторно итерируемый диапазон."""


class StepRangeIterator:
    """Итератор, хранящий независимое текущее состояние обхода."""

    def __init__(self, start: int, stop: int, step: int) -> None:
        self._stop = stop
        self._step = step
        self._current = start

    def __iter__(self) -> "StepRangeIterator":
        return self

    def __next__(self) -> int:
        value = self._current
        if (self._step > 0 and value >= self._stop) or (self._step < 0 and value <= self._stop):
            raise StopIteration
        self._current += self._step
        return value


class StepRange:
    """Ленивый целочисленный диапазон с ненулевым шагом."""

    def __init__(self, start: int, stop: int, step: int = 1) -> None:
        if not all(isinstance(value, int) for value in (start, stop, step)):
            raise TypeError("Границы и шаг должны быть целыми числами")
        if step == 0:
            raise ValueError("Шаг не должен быть равен нулю")
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self) -> StepRangeIterator:
        """Каждый вызов создаёт новый независимый итератор."""
        return StepRangeIterator(self.start, self.stop, self.step)

    def __len__(self) -> int:
        """Вычисляет количество элементов без их перебора."""
        distance = self.stop - self.start
        if (distance > 0 and self.step < 0) or (distance < 0 and self.step > 0) or distance == 0:
            return 0
        return (abs(distance) + abs(self.step) - 1) // abs(self.step)

    def __contains__(self, value: object) -> bool:
        """Проверяет границы и кратность шага за O(1)."""
        if not isinstance(value, int) or len(self) == 0:
            return False
        distance = value - self.start
        if distance % self.step != 0:
            return False
        index = distance // self.step
        return 0 <= index < len(self)

    def __repr__(self) -> str:
        if self.step == 1:
            return f"StepRange({self.start}, {self.stop})"
        return f"StepRange({self.start}, {self.stop}, {self.step})"


def main() -> None:
    print("=== Проверка StepRange ===")
    examples = [StepRange(0, 5), StepRange(5, 0, -1), StepRange(0, 0), StepRange(0, 5, -1)]
    for item in examples:
        print(f"{item!r} -> {list(item)}")

    print("\n=== Независимые итераторы ===")
    sequence = StepRange(0, 7, 2)
    first = iter(sequence)
    second = iter(sequence)
    print("first:", next(first))
    print("second:", next(second))
    print("first:", next(first))
    print("second:", next(second))

    print("\nДлина:", len(sequence))
    print("Есть число 4:", 4 in sequence)
    print("Есть число 5:", 5 in sequence)
    print("Представление:", repr(sequence))

    try:
        StepRange(0, 5, 0)
    except ValueError as error:
        print("Проверка нулевого шага:", error)

    large = StepRange(0, 10**9, 3)
    print("Количество элементов большого диапазона:", len(large))
    print("Проверка принадлежности 999999999:", 999999999 in large)

    small = StepRange(0, 100, 3)
    direct_check = 99
    print("Проверка 99 оператором in:", direct_check in small)
    print("Проверка 99 полным перебором:", any(value == direct_check for value in small))


if __name__ == "__main__":
    main()
