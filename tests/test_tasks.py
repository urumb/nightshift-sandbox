from datetime import date

import pytest

from taskboard import Board

TODAY = date(2026, 11, 28)


def test_add_and_open():
    b = Board()
    b.add("write README")
    assert [t.title for t in b.open_tasks()] == ["write README"]


def test_empty_title_rejected():
    with pytest.raises(ValueError):
        Board().add("   ")


def test_complete():
    b = Board()
    b.add("ship")
    b.complete("ship")
    assert b.open_tasks() == []


def test_overdue():
    b = Board()
    b.add("late", due=date(2026, 11, 20))
    b.add("fine", due=date(2026, 12, 20))
    assert [t.title for t in b.overdue(TODAY)] == ["late"]


def test_by_tag():
    b = Board()
    b.add("a", tags=["home"])
    b.add("b", tags=["work"])
    assert [t.title for t in b.by_tag("home")] == ["a"]
