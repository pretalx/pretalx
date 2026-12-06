"""V2-319 (ReviewTable.submissions_reviewed) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.request_user.pk
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request_user, self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import ReviewTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_review_stub(monkeypatch):
    none_result = ["EMPTY_QS"]
    values_result = [101, 102]
    filtered_qs = MagicMock()
    filtered_qs.values_list.return_value = values_result
    objects_mock = MagicMock()
    objects_mock.none.return_value = none_result
    objects_mock.filter.return_value = filtered_qs
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))
    return objects_mock, filtered_qs, none_result, values_result

def test_v2_319_bb_01_request_user_none(monkeypatch):
    objects_mock, _, none_result, _ = _make_review_stub(monkeypatch)
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = None
    table.event = SimpleNamespace(slug="ev")

    assert table.submissions_reviewed == none_result
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()

def test_v2_319_bb_02_request_user_pk_none(monkeypatch):
    objects_mock, _, none_result, _ = _make_review_stub(monkeypatch)
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = SimpleNamespace(pk=None)
    table.event = SimpleNamespace(slug="ev")

    assert table.submissions_reviewed == none_result
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()

def test_v2_319_bb_03_request_user_valid_pk(monkeypatch):
    objects_mock, filtered_qs, _, values_result = _make_review_stub(monkeypatch)
    user = SimpleNamespace(pk=42)
    event = SimpleNamespace(slug="ev")
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = user
    table.event = event

    assert table.submissions_reviewed == values_result
    objects_mock.none.assert_not_called()
    objects_mock.filter.assert_called_once_with(user=user, submission__event=event)
    filtered_qs.values_list.assert_called_once_with("submission_id", flat=True)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_review_stub_bva(monkeypatch):
    none_result = ["EMPTY_QS"]
    values_result = [10]
    filtered_qs = MagicMock()
    filtered_qs.values_list.return_value = values_result
    objects_mock = MagicMock()
    objects_mock.none.return_value = none_result
    objects_mock.filter.return_value = filtered_qs
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))
    return objects_mock, filtered_qs, none_result, values_result

def test_v2_319_bb_04_boundary_pk_zero(monkeypatch):
    objects_mock, _, none_result, _ = _make_review_stub_bva(monkeypatch)
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = SimpleNamespace(pk=0)
    table.event = SimpleNamespace(slug="ev")

    assert table.submissions_reviewed == none_result
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()

def test_v2_319_bb_05_boundary_pk_one(monkeypatch):
    objects_mock, filtered_qs, _, values_result = _make_review_stub_bva(monkeypatch)
    user = SimpleNamespace(pk=1)
    event = SimpleNamespace(slug="ev")
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = user
    table.event = event

    assert table.submissions_reviewed == values_result
    objects_mock.filter.assert_called_once_with(user=user, submission__event=event)
    filtered_qs.values_list.assert_called_once_with("submission_id", flat=True)
