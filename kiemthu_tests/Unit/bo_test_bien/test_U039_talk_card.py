# U039 (talk_card) — Bộ test Biên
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


def test_U039_BB_06():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=30), 20))
    assert len(lines) == 6
    assert "Alice" in lines[3]
    assert "en" in lines[4]


def test_U039_BB_07():
    lines = list(talk_card(_talk(title="A" * 16, duration=30), 20))
    assert "A" * 16 in lines[1]
    assert "…" not in lines[1]


def test_U039_BB_08():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKL", duration=25), 20))
    assert "ABCDEFGHIJKL" in lines[2]
    assert "…" not in lines[2]
