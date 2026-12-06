"""V2-012 (talk_card) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): talk.duration (phút) -> height=duration//5-1, số dòng tiêu đề sau wrap (text_width=col_width-4), talk & col_width (độ dài title so với chiều cao ô), độ dài speaker_str so với cutoff
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): talk.submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

def test_V2_012_BB_01():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert lines[0] == f"  \033[1m{'Talk':<16}\033[0m  "
    assert lines[1] == " " * 20
    assert lines[2] == f"  \033[33m{'Alice':<12}\033[0m  \033[38;5;246men\033[0m  "
    assert lines[3:] == [" " * 20, " " * 20]

def test_V2_012_BB_02():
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

def test_V2_012_BB_03():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=60), 20))
    assert len(lines) == 12
    assert "Alice" in lines[3]
    assert lines[4] == " " * 20
    assert "en" in lines[5]

def test_V2_012_BB_04():
    lines = list(talk_card(_talk(title=None, description="Lunch", duration=30), 20))
    assert len(lines) == 6
    assert lines[0] == " " * 20
    assert lines[1] == f"  \033[1m{'Lunch':<16}\033[0m  "
    assert lines[2:] == [" " * 20] * 4

def test_V2_012_BB_05():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=5), 20))
    assert len(lines) == 2
    assert "Talk" in lines[0]
    assert "Alice" in lines[1] and "en" in lines[1]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_012_BB_07():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=30), 20))
    assert len(lines) == 6
    assert "Alice" in lines[3]
    assert "en" in lines[4]

def test_V2_012_BB_10():
    lines = list(talk_card(_talk(title="A" * 16, duration=30), 20))
    assert "A" * 16 in lines[1]
    assert "…" not in lines[1]

def test_V2_012_BB_13():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKL", duration=25), 20))
    assert "ABCDEFGHIJKL" in lines[2]
    assert "…" not in lines[2]

def test_V2_012_BB_06():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert "Talk" in lines[0]
    assert "Alice" in lines[2] and "en" in lines[2]

def test_V2_012_BB_08():
    lines = list(
        talk_card(
            _talk(title="Alpha beta gamma delta epsilon zeta eta theta", speakers="Alice", duration=35),
            20,
        )
    )
    assert len(lines) == 7
    assert "…" in lines[2]
    assert len(lines[2].replace("\033[1m", "").replace("\033[0m", "").strip()) <= 16

def test_V2_012_BB_11():
    lines = list(talk_card(_talk(title="A" * 8 + " " + "B" * 8, duration=30), 20))
    assert "AAAAAAAA BBBBBB…" in lines[1]

def test_V2_012_BB_14():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKLM", duration=25), 20))
    assert "ABCDEFGHIJK…" in lines[2]


def test_V2_012_BB_09():
    lines = list(talk_card(_talk(title="A" * 15, duration=30), 20))
    assert "A" * 15 in lines[1]
    assert "…" not in lines[1]


def test_V2_012_BB_12():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJK", duration=25), 20))
    assert "ABCDEFGHIJK" in lines[2]
    assert "…" not in lines[2]
