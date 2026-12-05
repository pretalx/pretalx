# V2-125 (copy_slot) — Bộ test Hộp trắng (C2)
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


def test_c2_zero_fields_no_save(monkeypatch):
    """Phủ nhánh L69→L73 (thoát vòng lặp ngay, 0 lần) và L73→L75 (save=False)."""
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(id=2)
    src = SimpleNamespace(_meta=SimpleNamespace(fields=[]))
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.schedule is target
    assert new_slot.saved == 0


def test_c2_skip_id_and_schedule_and_copy_regular_fields_with_save(monkeypatch):
    """Phủ nhánh L69→L70 (lặp >= 2 lần), L70→L71 (Đúng), L70→L72 (Sai), L73→L74 (save=True)."""
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(id=2)
    src = SimpleNamespace(
        id=1,
        schedule=SimpleNamespace(id=1),
        room_id=4,
        description="talk",
        _meta=SimpleNamespace(
            fields=[
                _field("id"),
                _field("schedule"),
                _field("room", "room_id"),
                _field("description"),
            ]
        ),
    )
    new_slot = copy_slot(src, schedule=target, save=True)
    assert not hasattr(new_slot, "id")
    assert new_slot.schedule is target
    assert new_slot.room_id == 4
    assert new_slot.description == "talk"
    assert new_slot.saved == 1
