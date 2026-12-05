"""V2-319 (ReviewTable.submissions_reviewed) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: self.request_user (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import ReviewTable


def _make_review_stub(monkeypatch):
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
    objects_mock, _, none_result, _ = _make_review_stub(monkeypatch)
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = SimpleNamespace(pk=0)
    table.event = SimpleNamespace(slug="ev")

    assert table.submissions_reviewed == none_result
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()


def test_v2_319_bb_05_boundary_pk_one(monkeypatch):
    objects_mock, filtered_qs, _, values_result = _make_review_stub(monkeypatch)
    user = SimpleNamespace(pk=1)
    event = SimpleNamespace(slug="ev")
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = user
    table.event = event

    assert table.submissions_reviewed == values_result
    objects_mock.filter.assert_called_once_with(user=user, submission__event=event)
    filtered_qs.values_list.assert_called_once_with("submission_id", flat=True)
