"""Задание 5. Расширяемый журнал событий учебного курса."""

from abc import ABC, abstractmethod
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from datetime import date, datetime

from task_4 import Submission


class CourseEvent(ABC):
    """Абстрактный интерфейс события курса с временем создания."""

    def __init__(self) -> None:
        self._creation_time = datetime.now()

    @property
    @abstractmethod
    def student_id(self) -> str:
        """Идентификатор студента, к которому относится событие."""

    @property
    def creation_time(self) -> datetime:
        return self._creation_time

    @abstractmethod
    def describe(self) -> str:
        """Возвращает текстовое описание события."""


class SubmissionEvent(CourseEvent):
    """Событие сдачи лабораторной работы."""

    def __init__(self, submission: Submission) -> None:
        super().__init__()
        self.submission = submission

    @property
    def student_id(self) -> str:
        return self.submission.student_id

    def describe(self) -> str:
        return (f"Сдача лабораторной {self.submission.laboratory_id}: "
                f"попытка {self.submission.attempt}, балл {self.submission.score}")


class AttendanceEvent(CourseEvent):
    """Событие посещения занятия."""

    def __init__(self, student_id: str, attendance_date: date) -> None:
        super().__init__()
        self._student_id = student_id
        self.attendance_date = attendance_date

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return f"Посещение занятия: {self.attendance_date.isoformat()}"


class CommentEvent(CourseEvent):
    """Событие с текстовым комментарием."""

    def __init__(self, student_id: str, comment: str) -> None:
        super().__init__()
        self._student_id = student_id
        self.comment = comment

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return f"Комментарий: {self.comment}"


class DeadlineEvent(CourseEvent):
    """Событие, содержащее срок сдачи лабораторной работы."""

    def __init__(self, student_id: str, deadline: datetime) -> None:
        super().__init__()
        self._student_id = student_id
        self.deadline = deadline

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return f"Срок сдачи: {self.deadline:%d.%m.%Y %H:%M}"


class CourseJournal:
    """Журнал, сохраняющий события в порядке добавления."""

    def __init__(self) -> None:
        self.__events: list[CourseEvent] = []

    def add_event(self, event: CourseEvent) -> None:
        if not isinstance(event, CourseEvent):
            raise TypeError("В журнал можно добавлять только CourseEvent")
        self.__events.append(event)

    @property
    def events(self) -> tuple[CourseEvent, ...]:
        """Возвращает неизменяемую последовательность событий."""
        return tuple(self.__events)

    def __len__(self) -> int:
        return len(self.__events)

    def __iter__(self) -> Iterator[CourseEvent]:
        return iter(self.__events)

    def __getitem__(self, index: int | slice):
        return self.__events[index]

    def __str__(self) -> str:
        return f"Журнал курса: {len(self)} событий"

    def __repr__(self) -> str:
        return f"CourseJournal(events_count={len(self)})"

    def events_for_student(self, student_id: str) -> Iterator[CourseEvent]:
        """Лениво выдаёт события выбранного студента."""
        for event in self.__events:
            if event.student_id == student_id:
                yield event

    def events_by_type(self, event_type: type[CourseEvent]) -> Iterator[CourseEvent]:
        """Лениво выдаёт события заданного класса или его подклассов."""
        for event in self.__events:
            if isinstance(event, event_type):
                yield event

    def summary(self) -> dict:
        """Возвращает независимую сводку количества событий по типам и студентам."""
        by_type: dict[str, int] = {}
        by_student: dict[str, int] = {}
        for event in self.__events:
            type_name = type(event).__name__
            by_type[type_name] = by_type.get(type_name, 0) + 1
            by_student[event.student_id] = by_student.get(event.student_id, 0) + 1
        return {
            "total_events": len(self.__events),
            "events_by_type": by_type,
            "events_by_student": by_student,
        }


class ScoreView:
    """Повторно итерируемое представление оценок событий сдачи."""

    def __init__(self, events: Iterable[CourseEvent]) -> None:
        self._events = events

    def __iter__(self) -> Iterator[float]:
        for event in self._events:
            if isinstance(event, SubmissionEvent):
                yield event.submission.score


class FilteredJournalView:
    """Ленивое представление событий, удовлетворяющих предикату."""

    def __init__(self, journal: CourseJournal, predicate: Callable[[CourseEvent], bool]) -> None:
        self._journal = journal
        self._predicate = predicate

    def __iter__(self) -> Iterator[CourseEvent]:
        for event in self._journal:
            if self._predicate(event):
                yield event


def render_timeline(events: Iterable[CourseEvent]) -> str:
    """Формирует временную шкалу через общий метод describe()."""
    ordered = sorted(events, key=lambda event: event.creation_time)
    return "\n".join(
        f"{event.creation_time:%Y-%m-%d %H:%M:%S}: {event.describe()}"
        for event in ordered
    )


def is_s1_event(event: CourseEvent) -> bool:
    """Проверяет, относится ли событие к студенту s1."""
    return event.student_id == "s1"


def main() -> None:
    print("=== Журнал курса ===")
    journal = CourseJournal()
    journal.add_event(SubmissionEvent(Submission("s1", "lab1", 1, 80, "Первая попытка")))
    journal.add_event(AttendanceEvent("s2", date(2026, 10, 1)))
    journal.add_event(CommentEvent("s3", "Хорошая работа"))
    journal.add_event(SubmissionEvent(Submission("s1", "lab1", 2, 95, "Повторная попытка")))
    journal.add_event(AttendanceEvent("s1", date(2026, 10, 8)))
    journal.add_event(CommentEvent("s2", "Повтори тему итераторов"))
    journal.add_event(SubmissionEvent(Submission("s2", "lab2", 1, 88)))
    journal.add_event(AttendanceEvent("s3", date(2026, 10, 15)))
    journal.add_event(CommentEvent("s1", "Задание принято"))
    journal.add_event(SubmissionEvent(Submission("s3", "lab1", 1, 72)))

    print(journal)
    print("repr:", repr(journal))
    print("Количество:", len(journal))
    print("\nСобытия студента s1:")
    for event in journal.events_for_student("s1"):
        print(event.describe())
    print("\nСобытия посещения:")
    for event in journal.events_by_type(AttendanceEvent):
        print(event.describe())
    print("\nСрез [2:5]:")
    for event in journal[2:5]:
        print(event.describe())
    print("\nВременная шкала:")
    print(render_timeline(journal))

    scores = ScoreView(journal.events)
    score_values = list(scores)
    print("\nОценки:", score_values)
    print("Повторный обход:", list(scores))
    print("Статистика:", {
        "count": len(score_values),
        "average": sum(score_values) / len(score_values),
        "min": min(score_values),
        "max": max(score_values),
    })
    print("Сводка:", journal.summary())

    print("\n=== Расширение ===")
    journal.add_event(DeadlineEvent("s1", datetime(2026, 12, 1, 23, 59)))
    named_view = FilteredJournalView(journal, is_s1_event)
    lambda_view = FilteredJournalView(journal, lambda event: isinstance(event, DeadlineEvent))
    print("Именованная функция:", [event.describe() for event in named_view])
    print("Lambda:", [event.describe() for event in lambda_view])
    print("Повторный обход представления:", [event.describe() for event in named_view])


if __name__ == "__main__":
    main()
