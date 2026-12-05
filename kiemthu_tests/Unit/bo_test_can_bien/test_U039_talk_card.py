# U039 (talk_card) — Bộ test Cận biên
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


def test_U039_BB_09():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert "Talk" in lines[0]
    assert "Alice" in lines[2] and "en" in lines[2]


def test_U039_BB_10():
    lines = list(
        talk_card(
            _talk(title="Alpha beta gamma delta epsilon zeta eta theta", speakers="Alice", duration=35),
            20,
        )
    )
    assert len(lines) == 7
    assert "…" in lines[2]
    assert len(lines[2].replace("\033[1m", "").replace("\033[0m", "").strip()) <= 16


def test_U039_BB_11():
    lines = list(talk_card(_talk(title="A" * 8 + " " + "B" * 8, duration=30), 20))
    assert "AAAAAAAA BBBBBB…" in lines[1]


def test_U039_BB_12():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKLM", duration=25), 20))
    assert "ABCDEFGHIJK…" in lines[2]
