# U059 (draw_dt_line) — Bộ test Biên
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


def test_U059_BB_07():
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(dt_val, False, {"A": None}, {"A": None}, {"A": None}, ["A"], 4, {})
    assert res == " " * 14
