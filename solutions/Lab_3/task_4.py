course = "Основы Программирования"

def arithmetic_mean(values: list[float]) -> float:
    if not values:
        raise ValueError("Список значений не должен быть пустым.")
    return sum(values) / len(values)

def normalize_name(name: str) -> str:
    parts = name.split()
    if not parts:
        return ""
    return " ".join(part.capitalize() for part in parts)

def build_report(
    student: str,
    results: list[int],
    *,
    precision: int = 2,
    prefix: str = "Результат",
) -> str:
    if precision < 0:
        raise ValueError("Точность не может быть отрицательной.")
    if not results:
        return f"{prefix}: у студента {normalize_name(student)} нет результатов."
    average = arithmetic_mean(results)
    return (
        f"{prefix}: {normalize_name(student)}; "
        f"оценки: {results}; среднее: {average:.{precision}f}"
    )

def collect_tags(*tags: str, lowercase: bool = True) -> tuple[str, ...]:
    result = []
    seen = set()
    for tag in tags:
        cleaned = tag.strip()
        if lowercase:
            cleaned = cleaned.lower()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            result.append(cleaned)
    return tuple(result)

def apply_to_results(operation, values):
    return [operation(value) for value in values]

def make_threshold_checker(threshold):
    def check(score):
        return score >= threshold
    return check

def demonstrate_legb():
    def outer():
        topic = "Функции"
        def inner():
            nonlocal topic
            topic = "Области видимости"
            print("Вложенная функция:", topic)
            print("Глобальная переменная course:", course)
        inner()
        return topic
    return outer()

def add_result(value, results=None):
    if results is None:
        results = []
    results.append(value)
    return results

def main():
    assert arithmetic_mean([2, 4, 6]) == 4
    assert arithmetic_mean([1.5, 2.5]) == 2
    try:
        arithmetic_mean([])
        assert False
    except ValueError:
        pass
    assert normalize_name("  aNNa   ivANova ") == "Anna Ivanova"
    assert normalize_name("BORIS") == "Boris"
    assert normalize_name("   ") == ""
    assert build_report("anna", [4, 5], precision=1).endswith("среднее: 4.5")
    assert "нет результатов" in build_report("boris", [])
    assert build_report("daria", [5], prefix="Итог").startswith("Итог:")
    assert collect_tags(" Python ", "python", "SQL") == ("python", "sql")
    assert collect_tags(" A ", "a", lowercase=False) == ("A", "a")
    assert collect_tags("", "  ", "data") == ("data",)
    print(build_report("anna ivanova", [4, 5, 5], precision=1))
    print("Теги:", collect_tags(" Python ", "SQL", "python"))
    report_args = ["boris", [3, 4, 5]]
    print(build_report(*report_args, precision=2))
    report_options = {"precision": 1, "prefix": "Итог"}
    print(build_report("daria", [5, 4], **report_options))
    def double(value):
        return value * 2
    print("Именованная функция:", apply_to_results(double, [2, 3, 4]))
    print("Лямбда:", apply_to_results(lambda value: value + 1, [2, 3, 4]))
    passed_60 = make_threshold_checker(60)
    passed_75 = make_threshold_checker(75)
    print("Порог 60:", [passed_60(x) for x in [55, 60, 80]])
    print("Порог 75:", [passed_75(x) for x in [55, 60, 80]])
    print("LEGB:", demonstrate_legb())
    print("Добавление результатов:", add_result(5))
    print("Добавление результатов:", add_result(4))

if __name__ == "__main__":
    main()

