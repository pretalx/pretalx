# V2-350 (SubmissionViewMixin.submission_comment_count) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views.submission import SubmissionViewMixin

pytestmark = pytest.mark.unit


def test_c2_branch_L170_to_L175_true():
    """Phủ nhánh L170->L175 (Đúng): submission, pk, và feature flag đều True."""
    count_mock = MagicMock(return_value=7)
    view = SubmissionViewMixin()
    view.submission = SimpleNamespace(pk=1, comments=SimpleNamespace(count=count_mock))
    view.request = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: name == "use_submission_comments")
    )

    assert view.submission_comment_count == 7
    count_mock.assert_called_once_with()


def test_c2_branch_L170_to_exit_false():
    """Phủ nhánh L170->thoát hàm (Sai): trả về None khi thiếu submission / pk / flag."""
    for submission, flag in [
        (None, True),
        (SimpleNamespace(pk=None, comments=SimpleNamespace(count=MagicMock())), True),
        (SimpleNamespace(pk=1, comments=SimpleNamespace(count=MagicMock())), False),
    ]:
        view = SubmissionViewMixin()
        view.submission = submission
        view.request = SimpleNamespace(
            event=SimpleNamespace(get_feature_flag=lambda name, f=flag: f)
        )
        assert view.submission_comment_count is None
