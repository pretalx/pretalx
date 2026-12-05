"""V2-128 (draw_schedule_list) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `data` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

import datetime as dt
from types import SimpleNamespace

from pretalx.agenda.views.ascii import draw_schedule_list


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
