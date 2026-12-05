"""V2-191 (TalkSlot.id_suffix) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): all_slots (danh sách TalkSlot cùng (submission_id, schedule_id) sắp theo start), `all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event.get_feature_flag("present_multiple_times")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.schedule.models.slot import TalkSlot

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
