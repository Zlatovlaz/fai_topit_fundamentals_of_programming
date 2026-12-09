"""Задание 4. Объектная модель учебного курса."""

from dataclasses import dataclass


@dataclass
class Submission:
    """Результат одной попытки сдачи лабораторной работы."""

    student_id: str
    laboratory_id: str
    attempt: int
    score: float
    comment: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.student_id, str) or not self.student_id.strip():
            raise ValueError("Идентификатор студента должен быть непустой строкой")
        if not isinstance(self.laboratory_id, str) or not self.laboratory_id.strip():
            raise ValueError("Идентификатор лабораторной должен быть непустой строкой")
        if self.attempt <= 0:
            raise ValueError("Номер попытки должен быть положительным")
        if not 0 <= self.score <= 100:
            raise ValueError("Баллы должны находиться в диапазоне от 0 до 100")


class Student:
    """Студент курса, содержащий собственную историю сдач."""

    def __init__(self, student_id: str, name: str) -> None:
        self.check_id(student_id)
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя студента не должно быть пустым")
        self.student_id = student_id
        self.name = name
        self.__submissions: list[Submission] = []

    def add_submission(self, submission: Submission) -> None:
        """Добавляет результат, принадлежащий этому студенту."""
        if not isinstance(submission, Submission):
            raise TypeError("Ожидается объект Submission")
        if submission.student_id != self.student_id:
            raise ValueError("Сдача относится к другому студенту")
        self.__submissions.append(submission)

    @property
    def submissions(self) -> tuple[Submission, ...]:
        """Возвращает неизменяемое представление списка сдач."""
        return tuple(self.__submissions)

    @property
    def sorted_submissions(self) -> list[Submission]:
        """Возвращает отдельный список, отсортированный по попытке и баллу."""
        return sorted(self.__submissions, key=lambda item: (item.attempt, item.score))

    @property
    def average_score(self) -> float:
        """Вычисляет средний балл по всем попыткам; для пустого списка возвращает 0."""
        if not self.__submissions:
            return 0.0
        return sum(item.score for item in self.__submissions) / len(self.__submissions)

    def best_score(self, laboratory_id: str) -> float | None:
        """Возвращает лучший результат по лабораторной или None, если сдач нет."""
        scores = [item.score for item in self.__submissions if item.laboratory_id == laboratory_id]
        return max(scores) if scores else None

    def __len__(self) -> int:
        return len(self.__submissions)

    def __iter__(self):
        return iter(self.__submissions)

    def __str__(self) -> str:
        return f"Студент {self.name}: {len(self)} попыток, средний балл {self.average_score:.2f}"

    def __repr__(self) -> str:
        return f"Student(student_id={self.student_id!r}, name={self.name!r})"

    @classmethod
    def from_full_name(cls, student_id: str, full_name: str) -> "Student":
        """Альтернативный конструктор, принимающий полное имя."""
        return cls(student_id, full_name.strip())

    @staticmethod
    def check_id(student_id: str) -> bool:
        """Проверяет корректность идентификатора студента."""
        if not isinstance(student_id, str):
            raise TypeError("Идентификатор должен быть строкой")
        if not student_id.strip():
            raise ValueError("Идентификатор не должен быть пустым")
        return True


class Course:
    """Учебный курс, хранящий студентов по их идентификаторам."""

    def __init__(self) -> None:
        self.__students: dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        """Добавляет студента; повторная регистрация ID заменяет прежнюю запись."""
        if not isinstance(student, Student):
            raise TypeError("Ожидается объект Student")
        self.__students[student.student_id] = student

    def get_student(self, student_id: str) -> Student:
        """Возвращает студента по ID или возбуждает KeyError."""
        try:
            return self.__students[student_id]
        except KeyError:
            raise KeyError(f"Студент {student_id!r} не зарегистрирован на курсе") from None

    def submit(self, submission: Submission) -> None:
        """Передаёт результат зарегистрированному студенту."""
        self.get_student(submission.student_id).add_submission(submission)

    def top_students(self, limit: int = 3) -> list[Student]:
        """Возвращает до limit студентов с наибольшим средним баллом."""
        if limit < 0:
            raise ValueError("Лимит не может быть отрицательным")
        return sorted(self.__students.values(), key=lambda item: item.average_score, reverse=True)[:limit]

    def __contains__(self, student_id: object) -> bool:
        return student_id in self.__students

    def __len__(self) -> int:
        return len(self.__students)

    def __iter__(self):
        return iter(self.__students.values())


def main() -> None:
    print("=== Модель учебного курса ===")
    course = Course()
    students = [
        Student.from_full_name("s1", "Анна Иванова"),
        Student("s2", "Борис Петров"),
        Student("s3", "Вера Смирнова"),
    ]
    for student in students:
        course.add_student(student)

    submissions = [
        Submission("s1", "lab1", 1, 80, "Первая попытка"),
        Submission("s1", "lab1", 2, 95, "Повторная попытка"),
        Submission("s2", "lab1", 1, 88),
        Submission("s2", "lab2", 1, 91),
        Submission("s3", "lab1", 1, 72),
    ]
    for submission in submissions:
        course.submit(submission)

    print("Студентов на курсе:", len(course))
    print("Есть студент s1:", "s1" in course)
    for student in course:
        print(student)
        print("  сдачи:", student.submissions)
        print("  сортировка:", student.sorted_submissions)
    print("Лучшая оценка s1 по lab1:", course.get_student("s1").best_score("lab1"))
    print("Топ студентов:", course.top_students(3))
    print("Сравнение одинаковых по содержанию объектов:", submissions[0] == Submission("s1", "lab1", 1, 80, "Первая попытка"))


if __name__ == "__main__":
    main()
