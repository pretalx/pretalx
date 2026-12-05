"""V2-068 (get_line_parts) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: any(start/end) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U101 (get_line_parts) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('kwargs, expected', [(dict(start1='t', start2=None, end1=None, end2=None, run1=None, run2=None, fill_char='-'), ['┐']), (dict(start1='t', start2='t', end1='t', end2='t', run1=None, run2=None, fill_char='-'), ['┼']), (dict(start1=None, start2=None, end1='t', end2='t', run1=None, run2=None, fill_char='-'), ['┴']), (dict(start1='t', start2='t', end1=None, end2='t', run1=None, run2=None, fill_char='-'), ['┼'])], ids=['U101-BB-06', 'U101-BB-07', 'U101-BB-08', 'U101-BB-09'])
def test_get_line_parts(kwargs, expected):
    assert get_line_parts(**kwargs) == expected
