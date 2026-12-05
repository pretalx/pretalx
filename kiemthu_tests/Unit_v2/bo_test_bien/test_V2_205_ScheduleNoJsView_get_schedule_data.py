"""V2-205 (ScheduleNoJsView.get_schedule_data) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `ScheduleData(...).data` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleNoJsView


def _make_talk(title, start, room_pos=0, room_id=1):
    return SimpleNamespace(
        title=title,
        start=start,
        room=SimpleNamespace(position=room_pos, id=room_id),
    )


def test_V2_205_BB_04_boundary_zero_days(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    assert ScheduleNoJsView.get_schedule_data(view) == {"data": []}


def test_V2_205_BB_05_near_boundary_one_day(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[{"index": 1, "rooms": [{}]}])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    assert ScheduleNoJsView.get_schedule_data(view) == {
        "data": [{"index": 1, "talks": []}]
    }


def test_V2_205_BB_06_near_boundary_two_days(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    t1 = _make_talk("d1_t1", 1)
    t2 = _make_talk("d2_t2", 2)
    t3 = _make_talk("d2_t1", 1)
    raw = [
        {"index": 1, "rooms": [{"talks": [t1]}]},
        {"index": 2, "rooms": [{"talks": [t2]}, {"talks": [t3]}]},
    ]
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=raw)),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    result = ScheduleNoJsView.get_schedule_data(view)
    assert result == {
        "data": [
            {"index": 1, "talks": [t1]},
            {"index": 2, "talks": [t3, t2]},
        ]
    }
