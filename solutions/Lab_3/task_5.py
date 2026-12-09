students = {
    "Анна": [78, 91, 84, 88],
    "Борис": [60, 72, 68],
    "Дарья": [95, 93, 97, 90],
    "Илья": [55, 61],
}

def mean(values):
    if not values:
        return 0
    total = 0
    for value in values:
        total += value
    return total / len(values)

def minimum(values):
    if not values:
        return None
    result = values[0]
    for value in values:
        if value < result:
            result = value
    return result

def maximum(values):
    if not values:
        return None
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result

def classify(score):
    if score >= 90:
        return "отлично"
    elif score >= 75:
        return "хорошо"
    elif score >= 60:
        return "удовлетворительно"
    else:
        return "неудовлетворительно"

def student_summary(name, results):
    return {
        "name": name,
        "results": results.copy(),
        "average": mean(results),
        "minimum": minimum(results),
        "maximum": maximum(results),
        "category": classify(mean(results)),
    }

def group_summary(students):
    categories = {
        "отлично": 0,
        "хорошо": 0,
        "удовлетворительно": 0,
        "неудовлетворительно": 0,
    }
    total = 0
    results_count = 0
    for name, results in students.items():
        summary = student_summary(name, results)
        categories[summary["category"]] += 1
        for value in results:
            total += value
            results_count += 1
    if results_count == 0:
        average = 0
    else:
        average = total / results_count
    return {
        "student_count": len(students),
        "results_count": results_count,
        "average": average,
        "categories": categories,
    }

def find_top_students(students):
    best_average = None
    leaders = []
    for name, results in students.items():
        if not results:
            continue
        current_average = mean(results)
        if best_average is None or current_average > best_average:
            best_average = current_average
            leaders = [name]
        elif current_average == best_average:
            leaders.append(name)
    return leaders

def format_report(student_data, group_data):
    lines = ["ОТЧЁТ ПО РЕЗУЛЬТАТАМ ГРУППЫ", ""]
    for name, data in student_data.items():
        lines.append(f"Студент: {name}")
        lines.append(f"Оценки: {data['results']}")
        lines.append(f"Среднее: {data['average']:.2f}")
        lines.append(f"Минимум: {data['minimum']}")
        lines.append(f"Максимум: {data['maximum']}")
        lines.append(f"Категория: {data['category']}")
        lines.append("")
    lines.append("ОБЩАЯ СТАТИСТИКА")
    lines.append(f"Количество студентов: {group_data['student_count']}")
    lines.append(f"Количество оценок: {group_data['results_count']}")
    lines.append(f"Среднее группы: {group_data['average']:.2f}")
    lines.append("")
    lines.append("Количество студентов по категориям:")
    for category, count in group_data["categories"].items():
        lines.append(f"{category}: {count}")
    leaders = find_top_students(
        {name: data["results"] for name, data in student_data.items()}
    )
    lines.append("")
    lines.append("Лидеры группы: " + (
        ", ".join(leaders) if leaders else "нет"
    ))
    return "\n".join(lines)

def main():
    student_data = {}
    for name, results in students.items():
        student_data[name] = student_summary(name, results)
    group_data = group_summary(students)
    report = format_report(student_data, group_data)
    print(report)
    assert mean([2, 4, 6]) == 4
    assert mean([]) == 0
    assert mean([5]) == 5
    assert minimum([3, 1, 5]) == 1
    assert minimum([]) is None
    assert minimum([7]) == 7
    assert maximum([3, 1, 5]) == 5
    assert maximum([]) is None
    assert maximum([7]) == 7
    assert classify(95) == "отлично"
    assert classify(75) == "хорошо"
    assert classify(60) == "удовлетворительно"
    assert classify(59) == "неудовлетворительно"
    assert student_summary("Анна", [80, 100])["average"] == 90
    assert student_summary("Борис", [])["minimum"] is None
    assert group_summary({"Анна": [80, 100]})["average"] == 90
    assert group_summary({})["average"] == 0
    assert find_top_students({
        "Анна": [90, 100],
        "Борис": [80, 90],
        "Дарья": [95, 95],
    }) == ["Анна", "Дарья"]
    assert find_top_students({"Анна": [], "Борис": []}) == []
    test_students = {
        "Анна": [90],
        "Борис": [90],
    }
    test_data = {
        name: student_summary(name, results)
        for name, results in test_students.items()
    }
    test_group = group_summary(test_students)
    assert "Анна" in format_report(test_data, test_group)
    assert "Среднее группы: 90.00" in format_report(test_data, test_group)
    print("\nВсе проверки assert пройдены.")

if __name__ == "__main__":
    main()