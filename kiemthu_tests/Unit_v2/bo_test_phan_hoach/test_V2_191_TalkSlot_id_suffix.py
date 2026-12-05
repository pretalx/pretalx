# Biến đầu vào được kiểm thử: `all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`), `self.event.get_feature_flag("present_multiple_times")`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-191 · TalkSlot.id_suffix — Bộ test Phân hoạch."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.schedule.models.slot import TalkSlot


def _make_slot(*, flag_enabled, submission_id=10, schedule_id=20):
    event = SimpleNamespace(get_feature_flag=MagicMock(return_value=flag_enabled))
    return SimpleNamespace(
        event=event, submission_id=submission_id, schedule_id=schedule_id
    )


def _patch_slots(monkeypatch, slots):
    qs = MagicMock()
    qs.order_by.return_value = slots
    filter_mock = MagicMock(return_value=qs)
    monkeypatch.setattr(TalkSlot.objects, "filter", filter_mock)
    return filter_mock, qs


def test_V2_191_BB_01_feature_flag_disabled_returns_empty(monkeypatch):
    slot = _make_slot(flag_enabled=False)
    filter_mock, _ = _patch_slots(monkeypatch, [slot])

    assert TalkSlot.id_suffix.func(slot) == ""
    filter_mock.assert_not_called()


def test_V2_191_BB_02_single_slot_returns_empty(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    filter_mock, qs = _patch_slots(monkeypatch, [slot])

    assert TalkSlot.id_suffix.func(slot) == ""
    filter_mock.assert_called_once_with(submission_id=10, schedule_id=20)
    qs.order_by.assert_called_once_with("start")


def test_V2_191_BB_03_multiple_slots_first_index(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    _patch_slots(monkeypatch, [slot, object(), object()])

    assert TalkSlot.id_suffix.func(slot) == "-0"


def test_V2_191_BB_04_multiple_slots_last_index(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    _patch_slots(monkeypatch, [object(), object(), slot])

    assert TalkSlot.id_suffix.func(slot) == "-2"


def test_V2_191_BB_05_empty_slots_raises_value_error(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    _patch_slots(monkeypatch, [])

    with pytest.raises(ValueError):
        TalkSlot.id_suffix.func(slot)
