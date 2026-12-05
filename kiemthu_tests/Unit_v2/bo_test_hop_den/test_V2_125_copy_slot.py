"""V2-125 (copy_slot) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): slot._meta.fields
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): schedule, save
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.schedule.domain import slot as slot_module
from pretalx.schedule.domain.slot import copy_slot

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _FakeTalkSlot:
    def __init__(self, schedule=None):
        self.schedule = schedule
        self.saved = 0

    def save(self):
        self.saved += 1

def _field(name, attname=None):
    return SimpleNamespace(name=name, attname=attname or name)

def test_V2_125_BB_01(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(_meta=SimpleNamespace(fields=[]))
    new_slot = copy_slot(src, schedule=target)
    assert new_slot.schedule is target
    assert new_slot.saved == 1

def test_V2_125_BB_02(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        id=10,
        schedule="old",
        _meta=SimpleNamespace(fields=[_field("id"), _field("schedule")]),
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert not hasattr(new_slot, "id")
    assert new_slot.schedule is target
    assert new_slot.saved == 0

def test_V2_125_BB_03(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        id=10,
        schedule="old",
        room_id=3,
        start="2026-05-01T10:00",
        _meta=SimpleNamespace(
            fields=[
                _field("id"),
                _field("schedule"),
                _field("room", "room_id"),
                _field("start"),
            ]
        ),
    )
    new_slot = copy_slot(src, schedule=target, save=True)
    assert not hasattr(new_slot, "id")
    assert new_slot.schedule is target
    assert new_slot.room_id == 3
    assert new_slot.start == "2026-05-01T10:00"
    assert new_slot.saved == 1

def test_V2_125_BB_04(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        room_id=5,
        end="2026-05-01T11:00",
        _meta=SimpleNamespace(
            fields=[_field("room", "room_id"), _field("end")]
        ),
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.room_id == 5
    assert new_slot.end == "2026-05-01T11:00"
    assert new_slot.schedule is target
    assert new_slot.saved == 0

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_125_BB_05(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(_meta=SimpleNamespace(fields=[]))
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.schedule is target
    assert new_slot.saved == 0

def test_V2_125_BB_06(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        room_id=7, _meta=SimpleNamespace(fields=[_field("room", "room_id")])
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.room_id == 7

def test_V2_125_BB_07(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        id=99,
        room_id=8,
        _meta=SimpleNamespace(fields=[_field("id"), _field("room", "room_id")]),
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert not hasattr(new_slot, "id")
    assert new_slot.room_id == 8
