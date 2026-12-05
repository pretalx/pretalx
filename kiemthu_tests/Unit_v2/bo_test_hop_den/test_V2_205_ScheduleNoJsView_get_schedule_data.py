"""V2-205 (ScheduleNoJsView.get_schedule_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): ScheduleData(...).data
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): schedule.version
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleNoJsView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_talk_bva(title, start, room_pos=0, room_id=1):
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
    t1 = _make_talk_bva("d1_t1", 1)
    t2 = _make_talk_bva("d2_t2", 2)
    t3 = _make_talk_bva("d2_t1", 1)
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
