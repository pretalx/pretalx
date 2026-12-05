"""V2-205 (ScheduleNoJsView.get_schedule_data) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `ScheduleData(...).data`, `schedule.version` (từ `self.get_object()`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleNoJsView


def _make_talk(title, start, room_pos, room_id):
    return SimpleNamespace(
        title=title,
        start=start,
        room=SimpleNamespace(position=room_pos, id=room_id),
    )


def test_V2_205_BB_01_empty_data_versioned_schedule(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    stub_cls = MagicMock(return_value=SimpleNamespace(data=[]))
    monkeypatch.setattr(schedule_module, "ScheduleData", stub_cls)
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    result = ScheduleNoJsView.get_schedule_data(view)

    assert result == {"data": []}
    stub_cls.assert_called_once_with(
        sched, with_accepted=False, with_breaks=True, with_tags=True
    )


def test_V2_205_BB_02_wip_schedule_flattens_and_sorts_talks(monkeypatch):
    sched = SimpleNamespace(version=None)
    t_late = _make_talk("late", 20, 1, 10)
    t_early_b = _make_talk("early_b", 10, None, 5)
    t_early_a = _make_talk("early_a", 10, 2, 99)
    raw = [
        {
            "index": 1,
            "rooms": [
                {"talks": [t_late, t_early_b]},
                {"talks": [t_early_a]},
                {},
            ],
        }
    ]
    stub_cls = MagicMock(return_value=SimpleNamespace(data=raw))
    monkeypatch.setattr(schedule_module, "ScheduleData", stub_cls)
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    result = ScheduleNoJsView.get_schedule_data(view)

    assert len(result["data"]) == 1
    assert "rooms" not in result["data"][0]
    assert result["data"][0]["talks"] == [t_early_a, t_early_b, t_late]
    stub_cls.assert_called_once_with(
        sched, with_accepted=True, with_breaks=True, with_tags=True
    )


def test_V2_205_BB_03_missing_rooms_key_raises(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[{"index": 1}])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    with pytest.raises(KeyError):
        ScheduleNoJsView.get_schedule_data(view)
