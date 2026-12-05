# U312 (draw_ascii_schedule) — Bộ test Phân hoạch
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


def test_U312_BB_01():
    t1 = _talk(pk=1, title="Talk", speakers="Alice", locale="en", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), room="A")
    data = [{"start": dt.date(2026, 1, 1), "rooms": [{"name": "A", "talks": [t1]}]}]
    res = draw_ascii_schedule(data, output_format="list")
    assert "* \033[33m10:00\033[0m Talk, Alice (en); in A" in res


def test_U312_BB_02():
    t1 = _talk(pk=1, title="Talk", speakers="Alice", locale="en", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), room="A")
    data = [{"start": dt.date(2026, 1, 1), "rooms": [{"name": "A", "talks": [t1]}]}]
    res = draw_ascii_schedule(data)
    assert "        | A" in res


def test_U312_BB_03():
    t1 = _talk(pk=1, title="Talk", speakers="Alice", locale="en", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), room="A")
    data = [{"start": dt.date(2026, 1, 1), "rooms": [{"name": "A", "talks": [t1]}]}]
    assert draw_ascii_schedule(data, output_format="xyz") == draw_ascii_schedule(data)
