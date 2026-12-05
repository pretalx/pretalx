"""V2-068 (get_line_parts) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): any(start/end)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): run1 & (start2 or end2), run2 & (start1 or end1), run1 or run2 (không start/end), không gì cả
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

@pytest.mark.parametrize('kwargs, expected', [(dict(start1=None, start2='t', end1=None, end2=None, run1='t', run2=None, fill_char='-'), ['├']), (dict(start1=None, start2=None, end1='t', end2=None, run1=None, run2='t', fill_char='-'), ['┤']), (dict(start1='t', start2='t', end1=None, end2=None, run1=None, run2=None, fill_char='-'), ['┬']), (dict(start1=None, start2=None, end1=None, end2=None, run1='t', run2=None, fill_char='-'), ['│']), (dict(start1=None, start2=None, end1=None, end2=None, run1=None, run2=None, fill_char=' '), [' '])], ids=['U101-BB-01', 'U101-BB-02', 'U101-BB-03', 'U101-BB-04', 'U101-BB-05'])
def test_get_line_parts(kwargs, expected):
    assert get_line_parts(**kwargs) == expected

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('kwargs, expected', [(dict(start1='t', start2=None, end1=None, end2=None, run1=None, run2=None, fill_char='-'), ['┐']), (dict(start1='t', start2='t', end1='t', end2='t', run1=None, run2=None, fill_char='-'), ['┼']), (dict(start1=None, start2=None, end1='t', end2='t', run1=None, run2=None, fill_char='-'), ['┴']), (dict(start1='t', start2='t', end1=None, end2='t', run1=None, run2=None, fill_char='-'), ['┼'])], ids=['U101-BB-06', 'U101-BB-07', 'U101-BB-08', 'U101-BB-09'])
def test_get_line_parts_bva(kwargs, expected):
    assert get_line_parts(**kwargs) == expected
