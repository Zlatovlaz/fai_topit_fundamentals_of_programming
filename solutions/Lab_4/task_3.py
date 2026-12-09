"""Задание 3. Генераторы и ленивый конвейер обработки."""

from collections import deque
import gc
import tracemalloc


RAW_LINES = ["10.0", "", "12.5", "100.0", "11.5", "13.0", "9.5"]


def read_measurements(lines):
    """Преобразует непустые строки в числа с плавающей точкой."""
    for line in lines:
        if line.strip():
            yield float(line)


def filter_range(values, minimum: float, maximum: float):
    """Выдаёт значения, входящие в закрытый интервал [minimum, maximum]."""
    if minimum > maximum:
        raise ValueError("Минимум не может быть больше максимума")
    for value in values:
        if minimum <= value <= maximum:
            yield value


def moving_average(values, window_size: int):
    """Вычисляет скользящее среднее, храня только текущее окно."""
    if window_size <= 0:
        raise ValueError("Размер окна должен быть положительным")
    window = deque()
    total = 0.0
    for value in values:
        window.append(value)
        total += value
        if len(window) > window_size:
            total -= window.popleft()
        if len(window) == window_size:
            yield total / window_size


def take(n: int, iterable):
    """Выдаёт не более первых n элементов источника."""
    if n < 0:
        raise ValueError("n должен быть неотрицательным")
    iterator = iter(iterable)
    for _ in range(n):
        try:
            yield next(iterator)
        except StopIteration:
            return


def drop(n: int, iterable):
    """Пропускает первые n элементов и выдаёт оставшиеся."""
    if n < 0:
        raise ValueError("n должен быть неотрицательным")
    iterator = iter(iterable)
    for _ in range(n):
        try:
            next(iterator)
        except StopIteration:
            return
    yield from iterator


def batch(iterable, size: int):
    """Разбивает источник на последовательные списки размера size."""
    if size <= 0:
        raise ValueError("Размер пакета должен быть положительным")
    iterator = iter(iterable)
    while True:
        current_batch = []
        for _ in range(size):
            try:
                current_batch.append(next(iterator))
            except StopIteration:
                if current_batch:
                    yield current_batch
                return
        yield current_batch


def build_pipeline(lines):
    """Создаёт новый независимый конвейер обработки измерений."""
    numbers = read_measurements(lines)
    filtered = filter_range(numbers, 10.0, 20.0)
    return moving_average(filtered, 2)


def measure_memory(use_lazy: bool) -> tuple[int, int]:
    """Возвращает результат и пиковую память одного из двух подходов."""
    gc.collect()
    tracemalloc.start()
    if use_lazy:
        source = (number for number in range(100_000))
        doubled = (number * 2 for number in source)
        selected = (number for number in doubled if number % 3 == 0)
        result = sum(selected)
    else:
        source = list(range(100_000))
        doubled = [number * 2 for number in source]
        selected = [number for number in doubled if number % 3 == 0]
        result = sum(selected)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, peak


def main() -> None:
    print("=== Ленивый конвейер ===")
    pipeline = build_pipeline(RAW_LINES)
    print("Первое значение:", next(pipeline))
    print("Второе значение:", next(pipeline))
    print("Остаток:", list(pipeline))
    print("Повторный обход исчерпанного генератора:", list(pipeline))
    print("Новый конвейер:", list(build_pipeline(RAW_LINES)))

    print("\n=== Генераторные выражения и включения ===")
    print("Квадраты чётных чисел:", [number**2 for number in range(1, 21) if number % 2 == 0])
    print("Длины непустых строк:", {len(line) for line in RAW_LINES if line})
    print("Число и квадрат:", {number: number**2 for number in range(1, 11)})
    print("Сумма квадратов:", sum(number**2 for number in range(1_000_000)))

    print("\n=== Дополнительные генераторы ===")
    sample = moving_average(filter_range(read_measurements(RAW_LINES), 10.0, 20.0), 2)
    print("Первые два результата:", list(take(2, sample)))
    print("Пакеты:", list(batch(build_pipeline(RAW_LINES), 2)))
    print("После пропуска одного:", list(drop(1, build_pipeline(RAW_LINES))))

    lazy_result, lazy_peak = measure_memory(True)
    list_result, list_peak = measure_memory(False)
    print("\n=== Сравнение памяти ===")
    print("Результаты совпадают:", lazy_result == list_result)
    print(f"Пиковая память ленивого конвейера: {lazy_peak} байт")
    print(f"Пиковая память списков: {list_peak} байт")


if __name__ == "__main__":
    main()
