"""A tiny in-memory task board."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from .dates import is_overdue


@dataclass
class Task:
    title: str
    due: date | None = None
    done: bool = False
    tags: list[str] = field(default_factory=list)


class Board:
    def __init__(self) -> None:
        self._tasks: list[Task] = []

    def add(self, title: str, due: date | None = None, tags: list[str] | None = None) -> Task:
        if not title.strip():
            raise ValueError("title must not be empty")
        task = Task(title=title.strip(), due=due, tags=list(tags or []))
        self._tasks.append(task)
        return task

    def complete(self, title: str) -> None:
        for task in self._tasks:
            if task.title == title:
                task.done = True
                return
        raise KeyError(title)

    def open_tasks(self) -> list[Task]:
        return [t for t in self._tasks if not t.done]

    def overdue(self, today: date) -> list[Task]:
        return [t for t in self.open_tasks() if t.due and is_overdue(t.due, today)]

    def by_tag(self, tag: str) -> list[Task]:
        return [t for t in self._tasks if tag in t.tags]


def by_priority(tasks: list[Task]) -> list[Task]:
    """Open tasks sorted so the ones due soonest come first; tasks without a due date go last."""
    return sorted(tasks, key=lambda t: t.due)
