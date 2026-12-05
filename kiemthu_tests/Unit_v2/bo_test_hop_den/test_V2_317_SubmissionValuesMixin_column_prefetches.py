"""V2-317 (SubmissionValuesMixin.column_prefetches) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): columns
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import SubmissionValuesMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_v2_317_bb_01_regular_columns_only(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=SimpleNamespace(slug="ev"))

    result = SubmissionValuesMixin.column_prefetches(mixin, {"title", "state"})

    assert result == []
    slot_pf_mock.assert_not_called()

def test_v2_317_bb_02_tags_and_resources_columns(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=SimpleNamespace(slug="ev"))

    result = SubmissionValuesMixin.column_prefetches(mixin, {"tags", "resources"})

    assert result == ["tags", "resources"]
    slot_pf_mock.assert_not_called()

def test_v2_317_bb_03_slot_column_with_event(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"room"})

    assert result == [sentinel]
    slot_pf_mock.assert_called_once_with(event)

def test_v2_317_bb_04_tags_and_slot_column_with_event(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"tags", "start_time"})

    assert result == ["tags", sentinel]
    slot_pf_mock.assert_called_once_with(event)

def test_v2_317_bb_05_slot_column_without_event(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=None)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"room", "end"})

    assert result == []
    slot_pf_mock.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_v2_317_bb_06_boundary_empty_columns(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=SimpleNamespace(slug="ev"))

    result = SubmissionValuesMixin.column_prefetches(mixin, set())

    assert result == []
    slot_pf_mock.assert_not_called()

def test_v2_317_bb_07_boundary_one_slot_column(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"start"})

    assert result == [sentinel]
    slot_pf_mock.assert_called_once_with(event)

def test_v2_317_bb_08_boundary_two_slot_columns(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"start", "end_date"})

    assert result == [sentinel]
    slot_pf_mock.assert_called_once_with(event)
