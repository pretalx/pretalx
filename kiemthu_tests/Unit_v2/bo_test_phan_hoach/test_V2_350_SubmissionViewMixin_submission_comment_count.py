"""V2-350 (SubmissionViewMixin.submission_comment_count) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.submission.pk`, `self.submission.comments.count()`, `self.submission`, `get_feature_flag("use_submission_comments")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-350 (SubmissionViewMixin.submission_comment_count) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views.submission import SubmissionViewMixin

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
