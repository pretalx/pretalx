"""V2-128 (draw_schedule_list) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số ngày trong lịch (data), số talk trong ngày (talks)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
from pretalx.agenda.views.ascii import draw_schedule_list

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_talk(
    hour,
    minute,
    room_name="Main",
    title="Opening",
    speakers="Alice",
    locale="en",
    with_submission=True,
    description="Coffee Break",
):
    submission = (
        SimpleNamespace(
            title=title,
            display_speaker_names=speakers,
            content_locale=locale,
        )
        if with_submission
        else None
    )
    return SimpleNamespace(
        start=dt.datetime(2025, 5, 1, hour, minute),
        room=SimpleNamespace(name=room_name),
        submission=submission,
        description=description,
    )

def test_V2_128_BB_01_empty_data():
    assert draw_schedule_list([]) == ""

def test_V2_128_BB_02_date_without_talks():
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{}, {"talks": []}]}]
    assert draw_schedule_list(data) == ""

def test_V2_128_BB_03_talk_with_submission_and_speakers():
    talk = _make_talk(9, 30, room_name="Main", title="Opening", speakers="Alice", locale="en")
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": [talk]}]}]
    expected = (
        "\n\033[33m2025-05-01\033[0m\n"
        "* \033[33m09:30\033[0m Opening, Alice (en); in Main\n"
    )
    assert draw_schedule_list(data) == expected

def test_V2_128_BB_04_talk_with_submission_no_speakers():
    talk = _make_talk(10, 0, room_name="Hall A", title="Keynote", speakers="", locale="en")
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": [talk]}]}]
    result = draw_schedule_list(data)
    assert "Keynote, No speakers (en); in Hall A\n" in result

def test_V2_128_BB_05_talk_without_submission_break():
    talk = _make_talk(11, 0, room_name="Lobby", with_submission=False, description="Coffee Break")
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": [talk]}]}]
    expected = (
        "\n\033[33m2025-05-01\033[0m\n"
        "* \033[33m11:00\033[0m Coffee Break in Lobby\n"
    )
    assert draw_schedule_list(data) == expected

def test_V2_128_BB_06_multiple_rooms_sorted_by_start():
    talk_14 = _make_talk(14, 0, room_name="Room A", title="Afternoon")
    talk_10 = _make_talk(10, 0, room_name="Room B", title="Morning")
    data = [
        {
            "start": dt.date(2025, 5, 1),
            "rooms": [{"talks": [talk_14]}, {"talks": [talk_10]}],
        }
    ]
    result = draw_schedule_list(data)
    assert result.index("10:00") < result.index("14:00")
    assert result.index("Morning") < result.index("Afternoon")

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_talk_bva(day, hour, minute, title="Talk", room_name="Room 1"):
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
    day1 = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [_make_talk_bva(1, 9, 0, "T1")]}]}
    result = draw_schedule_list([day1])
    assert result.count("2025-05-01") == 1
    assert result.count("* \033[33m") == 1

def test_V2_128_BB_09_near_boundary_two_dates():
    day1 = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [_make_talk_bva(1, 9, 0, "T1")]}]}
    day2 = {"start": dt.date(2025, 5, 2), "rooms": [{"talks": [_make_talk_bva(2, 10, 0, "T2")]}]}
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
        "rooms": [{"talks": [_make_talk_bva(1, 9, 0, "Only")]}],
    }
    result = draw_schedule_list([one_talk_day])
    assert "2025-05-01" in result
    assert result.count("* \033[33m") == 1

def test_V2_128_BB_12_near_boundary_two_talks_in_date():
    t_late = _make_talk_bva(1, 15, 0, "Late")
    t_early = _make_talk_bva(1, 9, 0, "Early")
    two_talk_day = {
        "start": dt.date(2025, 5, 1),
        "rooms": [{"talks": [t_late, t_early]}],
    }
    result = draw_schedule_list([two_talk_day])
    assert result.count("* \033[33m") == 2
    assert result.index("09:00") < result.index("15:00")
