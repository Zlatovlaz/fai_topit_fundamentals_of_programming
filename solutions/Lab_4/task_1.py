"""Задание 1. Протокол итерации."""

from task_2 import StepRange


def consume(iterable) -> list:
    """Собирает элементы любого итерируемого объекта через iter() и next()."""
    iterator = iter(iterable)
    result = []
    while True:
        try:
            result.append(next(iterator))
        except StopIteration:
            return result


def my_enumerate(iterable, start: int = 0):
    """Генерирует пары (индекс, элемент), не используя enumerate()."""
    iterator = iter(iterable)
    index = start
    while True:
        try:
            value = next(iterator)
        except StopIteration:
            return
        yield index, value
        index += 1


def my_zip(first, second):
    """Генерирует пары элементов двух источников до исчерпания короткого."""
    first_iterator = iter(first)
    second_iterator = iter(second)
    while True:
        try:
            first_value = next(first_iterator)
            second_value = next(second_iterator)
        except StopIteration:
            return
        yield first_value, second_value


def main() -> None:
    values = [10, 20, 30]
    iterator = iter(values)
    print("=== Исследование итератора ===")
    print(iterator is values)
    print(iter(iterator) is iterator)
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    # После исчерпания итератора возникает StopIteration.
    # print(next(iterator))

    print("\n=== Проверка consume ===")
    print("Список:", consume([10, 20, 30]))
    print("Кортеж:", consume((10, 20, 30)))
    print("Строка:", consume("Python"))
    print("range:", consume(range(1, 6)))

    partly_used = iter([1, 2, 3, 4])
    print("Уже прочитано:", next(partly_used))
    print("Остаток:", consume(partly_used))

    reusable = [1, 2, 3]
    one_shot = iter(reusable)
    print("Повторный обход списка:", consume(reusable), consume(reusable))
    print("Первый обход итератора:", consume(one_shot))
    print("Второй обход того же итератора:", consume(one_shot))

    print("\n=== Собственные enumerate и zip ===")
    print("my_enumerate, список:", list(my_enumerate(["a", "b", "c"])))
    print("my_enumerate, строка:", list(my_enumerate("кот", start=1)))
    print("my_enumerate, генератор:", list(my_enumerate(x * 2 for x in range(3))))
    print("my_zip, списки:", list(my_zip([1, 2, 3], ["a", "b"])))
    print("my_zip, строки:", list(my_zip("кот", "домик")))
    print("my_zip, генераторы:", list(my_zip((x for x in range(3)), (x * 10 for x in range(2)))))
    custom_range = StepRange(1, 8, 2)
    print("my_enumerate, StepRange:", list(my_enumerate(custom_range)))
    print("my_zip, StepRange:", list(my_zip(custom_range, "abc")))


if __name__ == "__main__":
    main()
