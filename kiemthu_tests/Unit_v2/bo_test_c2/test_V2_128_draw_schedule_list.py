import datetime as dt
from types import SimpleNamespace

import pretalx.agenda.views.ascii as ascii_module
from pretalx.agenda.views.ascii import draw_schedule_list


def test_V2_128_C2_loop_exit_empty_data(monkeypatch):
    """Phủ nhánh L16->L38 (thoát vòng lặp ngay khi data rỗng)."""
    monkeypatch.setattr(ascii_module, "strip_control_characters", lambda s: str(s or ""))
    assert draw_schedule_list([]) == ""


def test_V2_128_C2_loop_enter_and_empty_talk_list(monkeypatch):
    """Phủ nhánh L16->L17 (lặp) và L21->L16 (if talk_list: Sai)."""
    monkeypatch.setattr(ascii_module, "strip_control_characters", lambda s: str(s or ""))
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": []}]}]
    assert draw_schedule_list(data) == ""


def test_V2_128_C2_loop_enter_and_non_empty_talk_list_both_branches(monkeypatch):
    """Phủ nhánh L16->L17 (lặp), L21->L22 (if talk_list: Đúng) với cả talk có/không có submission."""
    monkeypatch.setattr(ascii_module, "strip_control_characters", lambda s: str(s or ""))
    t1 = SimpleNamespace(
        start=dt.datetime(2025, 5, 1, 9, 0),
        room=SimpleNamespace(name="R1"),
        submission=SimpleNamespace(title="Intro", display_speaker_names="Bob", content_locale="en"),
        description="",
    )
    t2 = SimpleNamespace(
        start=dt.datetime(2025, 5, 1, 10, 0),
        room=SimpleNamespace(name="R1"),
        submission=SimpleNamespace(title="Panel", display_speaker_names="", content_locale="en"),
        description="",
    )
    t3 = SimpleNamespace(
        start=dt.datetime(2025, 5, 1, 11, 0),
        room=SimpleNamespace(name="Lobby"),
        submission=None,
        description="Break",
    )
    data = [
        {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [t3, t1, t2]}]},
        {"start": dt.date(2025, 5, 2), "rooms": []},
    ]
    result = draw_schedule_list(data)
    assert "2025-05-01" in result
    assert "2025-05-02" not in result
    assert "Intro, Bob (en); in R1" in result
    assert "Panel, No speakers (en); in R1" in result
    assert "Break in Lobby" in result
