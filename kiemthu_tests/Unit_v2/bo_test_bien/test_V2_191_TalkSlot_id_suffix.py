# Biến đầu vào được kiểm thử: `all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-191 · TalkSlot.id_suffix — Bộ test Giá trị biên & Cận biên."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.schedule.models.slot import TalkSlot


def _setup(monkeypatch, slots):
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        submission_id=1,
        schedule_id=2,
    )
    resolved = [slot if item == "SELF" else item for item in slots]
    qs = MagicMock()
    qs.order_by.return_value = resolved
    monkeypatch.setattr(TalkSlot.objects, "filter", lambda **kwargs: qs)
    return slot


def test_V2_191_BB_06_len_zero_raises_value_error(monkeypatch):
    slot = _setup(monkeypatch, [])
    with pytest.raises(ValueError):
        TalkSlot.id_suffix.func(slot)


def test_V2_191_BB_07_len_one_boundary_returns_empty(monkeypatch):
    slot = _setup(monkeypatch, ["SELF"])
    assert TalkSlot.id_suffix.func(slot) == ""


def test_V2_191_BB_08_len_two_first_position(monkeypatch):
    slot = _setup(monkeypatch, ["SELF", object()])
    assert TalkSlot.id_suffix.func(slot) == "-0"


def test_V2_191_BB_09_len_two_second_position(monkeypatch):
    slot = _setup(monkeypatch, [object(), "SELF"])
    assert TalkSlot.id_suffix.func(slot) == "-1"
