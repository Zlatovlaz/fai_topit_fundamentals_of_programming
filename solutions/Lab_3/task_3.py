from collections import defaultdict

submissions = [
    ("anna", "lab_01", 5),
    ("boris", "lab_01", 4),
    ("anna", "lab_02", 5),
    ("daria", "lab_01", 3),
    ("boris", "lab_02", 5),
    ("anna", "lab_01", 4),
]

students = {s[0] for s in submissions}
print("Студенты:", students)
submitted_labs = {s[1] for s in submissions}
print("Сданные лабораторные:", submitted_labs)
attempts_by_student = defaultdict(list)
best_scores = defaultdict(int)
attempt_counts = defaultdict(int)
for submission in submissions:
    attempts_by_student[submission[0]].append(submission[1:])
    best_scores[submission[:2]] = max(
        submission[2],
        best_scores[submission[:2]]
    )
    attempt_counts[submission[:2]] += 1

print("Попытки по студентам:", dict(attempts_by_student))
print("Лучшие результаты:", dict(best_scores))
print("Количество попыток:", dict(attempt_counts))
lab_01_students = {
    s for s, lab, score in submissions if lab == "lab_01"
}
lab_02_students = {
    s for s, lab, score in submissions if lab == "lab_02"
}
print(
    "Студенты, сдавшие обе лабораторные:",
    lab_01_students & lab_02_students
)
new_submission = ("daria", "lab_02", 5)
submissions.append(new_submission)
students.add(new_submission[0])
submitted_labs.add(new_submission[1])
attempts_by_student[new_submission[0]].append(new_submission[1:])
best_scores[new_submission[:2]] = max(
    new_submission[2],
    best_scores[new_submission[:2]]
)
attempt_counts[new_submission[:2]] += 1
print("\n=== После добавления новой сдачи ===")
print("Студенты:", students)
print("Сданные лабораторные:", submitted_labs)
print("Попытки по студентам:", dict(attempts_by_student))
print("Лучшие результаты:", dict(best_scores))
print("Количество попыток:", dict(attempt_counts))
print("\nВведите команду или нажмите ENTER для завершения.")
inp = input("$ ")
while inp != "":
    cmd = inp.split()
    match cmd:
        case ["student", student]:
            if student in students:
                print(
                    f"Попытки студента {student}: "
                    f"{attempts_by_student[student]}"
                )
            else:
                print("Студент не найден")
        case ["completed", lab]:
            if lab not in submitted_labs:
                print("Такую лабораторную не сдавали")
            else:
                lab_students = {
                    s for s, submitted_lab, score in submissions
                    if submitted_lab == lab
                }
                print(
                    f"Студенты, сдавшие {lab}: {lab_students}"
                )
        case ["best", student, lab]:
            key = (student, lab)
            if key in best_scores:
                print(
                    f"Лучший результат {student} по {lab}: "
                    f"{best_scores[key]}"
                )
            else:
                print("Результат не найден")
        case ["attempts", student, lab]:
            key = (student, lab)
            if key in attempt_counts:
                print(
                    f"Количество попыток {student} по {lab}: "
                    f"{attempt_counts[key]}"
                )
            else:
                print("Результат не найден")
        case _:
            print("Неизвестная или неполная команда")
    inp = input("$ ")
