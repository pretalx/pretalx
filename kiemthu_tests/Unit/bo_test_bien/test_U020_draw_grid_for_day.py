# U020 (draw_grid_for_day) — Bộ test Biên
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
