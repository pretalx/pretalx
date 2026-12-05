"""V2-128 (draw_schedule_list) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `data` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

import datetime as dt
from types import SimpleNamespace

from pretalx.agenda.views.ascii import draw_schedule_list


def _make_talk(day, hour, minute, title="Talk", room_name="Room 1"):
    return SimpleNamespace(
        start=dt.datetime(2025, 5, day, hour, minute),
        room=SimpleNamespace(name=room_name),
        submission=SimpleNamespace(
            title=title,
            display_speaker_names="Speaker",
            content_locale="en",
        ),
        description="",
    )


def test_V2_128_BB_07_boundary_zero_dates():
    assert draw_schedule_list([]) == ""


def test_V2_128_BB_08_near_boundary_one_date():
    day1 = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [_make_talk(1, 9, 0, "T1")]}]}
    result = draw_schedule_list([day1])
    assert result.count("2025-05-01") == 1
    assert result.count("* \033[33m") == 1


def test_V2_128_BB_09_near_boundary_two_dates():
    day1 = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [_make_talk(1, 9, 0, "T1")]}]}
    day2 = {"start": dt.date(2025, 5, 2), "rooms": [{"talks": [_make_talk(2, 10, 0, "T2")]}]}
    result = draw_schedule_list([day1, day2])
    assert "2025-05-01" in result
    assert "2025-05-02" in result
    assert result.index("2025-05-01") < result.index("2025-05-02")
    assert result.count("* \033[33m") == 2


def test_V2_128_BB_10_boundary_zero_talks_in_date():
    empty_day = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": []}]}
    assert draw_schedule_list([empty_day]) == ""


def test_V2_128_BB_11_near_boundary_one_talk_in_date():
    one_talk_day = {
        "start": dt.date(2025, 5, 1),
        "rooms": [{"talks": [_make_talk(1, 9, 0, "Only")]}],
    }
    result = draw_schedule_list([one_talk_day])
    assert "2025-05-01" in result
    assert result.count("* \033[33m") == 1


def test_V2_128_BB_12_near_boundary_two_talks_in_date():
    t_late = _make_talk(1, 15, 0, "Late")
    t_early = _make_talk(1, 9, 0, "Early")
    two_talk_day = {
        "start": dt.date(2025, 5, 1),
        "rooms": [{"talks": [t_late, t_early]}],
    }
    result = draw_schedule_list([two_talk_day])
    assert result.count("* \033[33m") == 2
    assert result.index("09:00") < result.index("15:00")
