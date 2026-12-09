def proverka(std_res: int, wrk_type: str, misses: int):
    if std_res not in range(0,101) or wrk_type not in {'exam', 'project', 'practice'} or misses not in range(0,6):
        return  "Ошибка формата входных данных"
    return 'Всё в порядке'

def level(std_res,wrk_type,misses):
    if proverka(std_res,wrk_type,misses) == 'Всё в порядке' and misses<=3:
        if 90<=std_res:
            return 'Уровень результата: отличный'
        elif 75<=std_res:
            return 'Уровень результата: хороший'
        elif 60<=std_res:
            return 'Уровень результата: удовлетворительный'
        else:
            return 'Уровень результата: недостаточный'
    elif proverka(std_res,wrk_type,misses) == 'Всё в порядке' and misses>3:
        if 90<=std_res:
            return 'Уровень результата: хороший'
        elif 75<=std_res:
            return 'Уровень результата: удовлетворительный'
        elif 60 <= std_res:
            return  'Уровень результата: недостаточный'
        else:
            return 'Уровень результата: недостаточный'
    return None

def wtype(std_res,wrk_type,misses):
    if proverka(std_res,wrk_type,misses) == 'Всё в порядке':
        match wrk_type:
            case "exam":
                return "экзаменационная работа"
            case "project":
                return "проектная работа"
            case "practice":
                return "практическая работа"
            case _:
                return "неизвестный тип работы"
    return None

std_res = int(input())
wrk_type= input()
misses = int(input())
print(level(std_res,wrk_type,misses))
print(wtype(std_res,wrk_type,misses))
print(proverka(std_res,wrk_type,misses))

records = [
    (0, 'exam', 0),
    (59, 'project', 0),
    (60, 'practice', 0),
    (74, 'exam', 0),
    (75, 'project', 0),
    (89, 'practice', 0),
    (90, 'exam', 0),
    (100, 'project', 0),
    (90, 'exam', 4),
    (75, 'practice', 5),
    (60, 'project', 4),
    (100, 'exam', 3),
    (101, 'exam', 0),
    (80, 'unknown', 0),
    (80, 'exam', 6)
]

counts = {
    'Уровень результата: отличный': 0,
    'Уровень результата: хороший': 0,
    'Уровень результата: удовлетворительный': 0,
    'Уровень результата: недостаточный': 0
}

print('\nРезультаты обработки списка:')

for record in records:
    score, work, absences = record

    if proverka(score, work, absences) == 'Всё в порядке':
        work_name = wtype(score, work, absences)
        result_level = level(score, work, absences)

        print(
            f'Баллы: {score}; '
            f'Работа: {work_name}; '
            f'Пропуски: {absences}; '
            f'{result_level}'
        )

        counts[result_level] += 1

    else:
        print(proverka(score, work, absences))

for result_level, amount in counts.items():
    print(f'{result_level}: {amount}')