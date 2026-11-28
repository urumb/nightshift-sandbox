from datetime import date

from taskboard.dates import days_left, format_due, is_overdue, next_weekday, parse_due

TODAY = date(2026, 11, 28)


def test_parse_due():
    assert parse_due(" 2026-11-30 ") == date(2026, 11, 30)


def test_days_left():
    assert days_left(date(2026, 11, 30), TODAY) == 2


def test_is_overdue():
    assert is_overdue(date(2026, 11, 27), TODAY)
    assert not is_overdue(TODAY, TODAY)


def test_format_due():
    assert format_due(TODAY, TODAY) == "due today"
    assert format_due(date(2026, 11, 29), TODAY) == "due tomorrow"
    assert format_due(date(2026, 12, 1), TODAY) == "due in 3 days"
    assert format_due(date(2026, 11, 27), TODAY) == "overdue by 1 day"
    assert format_due(date(2026, 11, 25), TODAY) == "overdue by 3 days"


def test_next_weekday():
    assert next_weekday(TODAY, 0) == date(2026, 11, 30)  # Saturday -> Monday
    assert next_weekday(date(2026, 11, 30), 0) == date(2026, 12, 7)
