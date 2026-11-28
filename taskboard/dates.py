"""Due-date helpers for the taskboard demo app."""
from __future__ import annotations

from datetime import date, datetime, timedelta


def parse_due(text: str) -> date:
    """Parse a due date written as YYYY-MM-DD."""
    return datetime.strptime(text.strip(), "%Y-%m-%d").date()


def days_left(due: date, today: date) -> int:
    """Whole days from today until the due date (negative when overdue)."""
    return (due - today).days


def is_overdue(due: date, today: date) -> bool:
    return days_left(due, today) < 0


def format_due(due: date, today: date) -> str:
    """Human label for a due date."""
    left = days_left(due, today)
    if left < 0:
        return f"overdue by {-left} day" + ("s" if left < -1 else "")
    if left == 0:
        return "due today"
    if left == 1:
        return "due tomorrow"
    return f"due in {left} days"


def next_weekday(start: date, weekday: int) -> date:
    """Next date after `start` that falls on `weekday` (Mon=0)."""
    ahead = (weekday - start.weekday()) % 7
    if ahead == 0:
        ahead = 7
    return start + timedelta(days=ahead)
