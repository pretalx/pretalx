"""V2-125 (copy_slot) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `slot._meta.fields`, `schedule`, `save` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-125 (copy_slot) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.schedule.domain import slot as slot_module
from pretalx.schedule.domain.slot import copy_slot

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
