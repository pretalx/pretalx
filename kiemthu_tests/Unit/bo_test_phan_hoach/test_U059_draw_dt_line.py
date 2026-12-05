# U059 (draw_dt_line) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.agenda.views.ascii import (
    draw_ascii_schedule,
    draw_dt_line,
    draw_grid_for_day,
    get_line_parts,
    talk_card,
)


def _talk(pk=1, title="Talk", speakers="Alice", locale="en", duration=30, start=None, end=None, room="A", description=""):
    sub = SimpleNamespace(title=title, display_speaker_names=speakers, content_locale=locale) if title is not None else None
    return SimpleNamespace(
        pk=pk,
        submission=sub,
        description=description,
        duration=duration,
        start=start,
        local_end=end,
        room=SimpleNamespace(name=room),
    )


def test_U059_BB_01():
    t = SimpleNamespace(pk=1)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(dt_val, True, {"A": t}, {"A": None}, {"A": None}, ["A"], 4, {})
    assert res == "10:00 --┌────┐"


def test_U059_BB_02():
    t1, t2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(
        dt_val,
        False,
        {"A": None, "B": None},
        {"A": t1, "B": t2},
        {"A": None, "B": None},
        ["A", "B"],
        4,
        {1: iter(["xxxx"]), 2: iter(["yyyy"])},
    )
    assert res == "        │xxxx│yyyy│"


def test_U059_BB_03():
    t2 = SimpleNamespace(pk=2)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(
        dt_val,
        True,
        {"A": None, "B": t2},
        {"A": None, "B": None},
        {"A": None, "B": None},
        ["A", "B"],
        4,
        {},
    )
    assert res == "10:00 -------┌────┐"


def test_U059_BB_04():
    t1 = SimpleNamespace(pk=1)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(
        dt_val,
        False,
        {"A": None, "B": None},
        {"A": None, "B": None},
        {"A": t1, "B": None},
        ["A", "B"],
        4,
        {},
    )
    assert res == "        └────┘     "


def test_U059_BB_05():
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    with pytest.raises(IndexError):
        draw_dt_line(dt_val, True, {}, {}, {}, [], 4, {})


def test_U059_BB_06():
    t2 = SimpleNamespace(pk=2)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    with pytest.raises(StopIteration):
        draw_dt_line(
            dt_val,
            False,
            {"A": None, "B": None},
            {"A": None, "B": t2},
            {"A": None, "B": None},
            ["A", "B"],
            4,
            {2: iter([])},
        )
