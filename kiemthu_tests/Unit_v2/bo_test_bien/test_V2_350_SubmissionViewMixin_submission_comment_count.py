"""V2-350 (SubmissionViewMixin.submission_comment_count) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.submission.pk`, `self.submission.comments.count()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-350 (SubmissionViewMixin.submission_comment_count) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views.submission import SubmissionViewMixin

pytestmark = pytest.mark.unit


def _make_view(pk, count_value):
    count_mock = MagicMock(return_value=count_value)
    view = SubmissionViewMixin()
    view.submission = SimpleNamespace(pk=pk, comments=SimpleNamespace(count=count_mock))
    view.request = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: name == "use_submission_comments")
    )
    return view, count_mock


def test_V2_350_BB_05_boundary_pk_zero_returns_none():
    view, count_mock = _make_view(pk=0, count_value=3)

    assert view.submission_comment_count is None
    count_mock.assert_not_called()


def test_V2_350_BB_06_adjacent_boundary_pk_one_returns_count():
    view, count_mock = _make_view(pk=1, count_value=3)

    assert view.submission_comment_count == 3
    count_mock.assert_called_once_with()


def test_V2_350_BB_07_boundary_comment_count_zero():
    view, count_mock = _make_view(pk=1, count_value=0)

    result = view.submission_comment_count
    assert result == 0
    assert result is not None
    count_mock.assert_called_once_with()


def test_V2_350_BB_08_adjacent_boundary_comment_count_one():
    view, count_mock = _make_view(pk=1, count_value=1)

    assert view.submission_comment_count == 1
    count_mock.assert_called_once_with()
