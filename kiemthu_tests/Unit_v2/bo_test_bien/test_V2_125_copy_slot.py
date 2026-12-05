"""V2-125 (copy_slot) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `slot._meta.fields` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-125 (copy_slot) — Bộ test Giá trị biên & Cận biên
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
