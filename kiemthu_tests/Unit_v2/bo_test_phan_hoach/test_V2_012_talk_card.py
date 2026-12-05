"""V2-012 (talk_card) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: talk.duration (phút) -> height=duration//5-1, số dòng tiêu đề sau wrap (text_width=col_width-4), talk & col_width (độ dài title so với chiều cao ô), độ dài speaker_str so với cutoff, talk.submission (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U039 (talk_card) — Bộ test Phân hoạch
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


def test_U039_BB_01():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert lines[0] == f"  \033[1m{'Talk':<16}\033[0m  "
    assert lines[1] == " " * 20
    assert lines[2] == f"  \033[33m{'Alice':<12}\033[0m  \033[38;5;246men\033[0m  "
    assert lines[3:] == [" " * 20, " " * 20]


def test_U039_BB_02():
    lines = list(
        talk_card(
            _talk(
                title="Alpha beta gamma delta epsilon zeta eta theta",
                speakers="ABCDEFGHIJKLMNOPQ",
                locale="en",
                duration=35,
            ),
            20,
        )
    )
    assert len(lines) == 7
    assert "…" in lines[2]
    assert len(lines[2].replace("\033[1m", "").replace("\033[0m", "").strip()) <= 16
    assert "ABCDEFGHIJKLMNO…" in lines[4]
    assert "en" in lines[5]


def test_U039_BB_03():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=60), 20))
    assert len(lines) == 12
    assert "Alice" in lines[3]
    assert lines[4] == " " * 20
    assert "en" in lines[5]


def test_U039_BB_04():
    lines = list(talk_card(_talk(title=None, description="Lunch", duration=30), 20))
    assert len(lines) == 6
    assert lines[0] == " " * 20
    assert lines[1] == f"  \033[1m{'Lunch':<16}\033[0m  "
    assert lines[2:] == [" " * 20] * 4


def test_U039_BB_05():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=5), 20))
    assert len(lines) == 2
    assert "Talk" in lines[0]
    assert "Alice" in lines[1] and "en" in lines[1]
