"""V2-350 (SubmissionViewMixin.submission_comment_count) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.submission.pk, self.submission.comments.count()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.submission, get_feature_flag("use_submission_comments")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.orga.views.submission import SubmissionViewMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_view(submission, comments_flag):
    view = SubmissionViewMixin()
    view.submission = submission
    event = SimpleNamespace(
        get_feature_flag=MagicMock(
            side_effect=lambda name: comments_flag if name == "use_submission_comments" else False
        )
    )
    view.request = SimpleNamespace(event=event)
    return view

def test_V2_350_BB_01_valid_submission_and_flag_enabled_returns_count():
    count_mock = MagicMock(return_value=5)
    submission = SimpleNamespace(pk=42, comments=SimpleNamespace(count=count_mock))
    view = _make_view(submission, True)

    assert view.submission_comment_count == 5
    count_mock.assert_called_once_with()

def test_V2_350_BB_02_none_submission_returns_none():
    view = _make_view(None, True)

    assert view.submission_comment_count is None

def test_V2_350_BB_03_unsaved_submission_none_pk_returns_none():
    count_mock = MagicMock(return_value=5)
    submission = SimpleNamespace(pk=None, comments=SimpleNamespace(count=count_mock))
    view = _make_view(submission, True)

    assert view.submission_comment_count is None
    count_mock.assert_not_called()

def test_V2_350_BB_04_feature_flag_disabled_returns_none():
    count_mock = MagicMock(return_value=5)
    submission = SimpleNamespace(pk=42, comments=SimpleNamespace(count=count_mock))
    view = _make_view(submission, False)

    assert view.submission_comment_count is None
    count_mock.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_view_bva(pk, count_value):
    count_mock = MagicMock(return_value=count_value)
    view = SubmissionViewMixin()
    view.submission = SimpleNamespace(pk=pk, comments=SimpleNamespace(count=count_mock))
    view.request = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: name == "use_submission_comments")
    )
    return view, count_mock

def test_V2_350_BB_05_boundary_pk_zero_returns_none():
    view, count_mock = _make_view_bva(pk=0, count_value=3)

    assert view.submission_comment_count is None
    count_mock.assert_not_called()

def test_V2_350_BB_06_adjacent_boundary_pk_one_returns_count():
    view, count_mock = _make_view_bva(pk=1, count_value=3)

    assert view.submission_comment_count == 3
    count_mock.assert_called_once_with()

def test_V2_350_BB_07_boundary_comment_count_zero():
    view, count_mock = _make_view_bva(pk=1, count_value=0)

    result = view.submission_comment_count
    assert result == 0
    assert result is not None
    count_mock.assert_called_once_with()

def test_V2_350_BB_08_adjacent_boundary_comment_count_one():
    view, count_mock = _make_view_bva(pk=1, count_value=1)

    assert view.submission_comment_count == 1
    count_mock.assert_called_once_with()
