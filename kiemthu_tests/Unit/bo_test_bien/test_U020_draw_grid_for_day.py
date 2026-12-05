# U020 (draw_grid_for_day) — Bộ test Biên & Cận biên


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


def test_U020_BB_06():
    assert draw_grid_for_day({"rooms": [{"name": "A", "talks": []}]}) is None


def test_U020_BB_07():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 0), duration=5)
    day = {
        "first_start": dt.datetime(2026, 1, 1, 10, 0),
        "last_end": dt.datetime(2026, 1, 1, 10, 0),
        "rooms": [{"name": "A", "talks": [t1]}],
    }
    lines = draw_grid_for_day(day, col_width=20).splitlines()
    assert len(lines) == 2
    assert lines[1].startswith("10:00 --")


def test_U020_BB_08():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    lines = draw_grid_for_day({"rooms": [{"name": "A", "talks": [t1]}]}, col_width=20).splitlines()
    assert lines[0] == "        | " + "A".ljust(18)
    assert len(lines) == 8
    assert lines[1].startswith("10:00 --")
    assert lines[7].startswith("10:30 --")
    assert all(line.startswith(" " * 8) for line in lines[2:7])


def test_U020_BB_09():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    t2 = _talk(pk=2, start=dt.datetime(2026, 1, 1, 10, 15), end=dt.datetime(2026, 1, 1, 10, 45), duration=30)
    lines = draw_grid_for_day(
        {"rooms": [{"name": "A", "talks": [t1]}, {"name": "B", "talks": [t2]}]},
        col_width=20,
    ).splitlines()
    assert " | " in lines[0]
    assert "A" in lines[0] and "B" in lines[0]
    assert len(lines) == 11


def test_U020_BB_10():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 5), duration=5)
    lines = draw_grid_for_day({"rooms": [{"name": "A", "talks": [t1]}]}, col_width=20).splitlines()
    assert len(lines) == 3
    assert lines[1].startswith("10:00 --")
    assert lines[2].startswith(" " * 8)
