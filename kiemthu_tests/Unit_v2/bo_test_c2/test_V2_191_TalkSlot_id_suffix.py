"""V2-191 · TalkSlot.id_suffix — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.schedule.models.slot import TalkSlot


def test_V2_191_C2_01_flag_false():
    # Phủ L221->L222 (Đúng)
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: False),
        submission_id=1,
        schedule_id=2,
    )
    assert TalkSlot.id_suffix.func(slot) == ""


def test_V2_191_C2_02_flag_true_single_slot(monkeypatch):
    # Phủ L221->L223 (Sai) và L228->L229 (Đúng)
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        submission_id=1,
        schedule_id=2,
    )
    qs = MagicMock()
    qs.order_by.return_value = [slot]
    monkeypatch.setattr(TalkSlot.objects, "filter", lambda **kwargs: qs)
    assert TalkSlot.id_suffix.func(slot) == ""


def test_V2_191_C2_03_flag_true_multiple_slots(monkeypatch):
    # Phủ L221->L223 (Sai) và L228->L230 (Sai)
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        submission_id=1,
        schedule_id=2,
    )
    qs = MagicMock()
    qs.order_by.return_value = [object(), slot]
    monkeypatch.setattr(TalkSlot.objects, "filter", lambda **kwargs: qs)
    assert TalkSlot.id_suffix.func(slot) == "-1"
