# V2-212 (ReviewWriteSerializer.validate_submission) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework.exceptions import ValidationError

from pretalx.api.serializers.review import ReviewWriteSerializer

pytestmark = pytest.mark.unit


def _make_serializer_stub(user, exists_result):
    qs = MagicMock()
    qs.exists.return_value = exists_result
    reviews = MagicMock()
    reviews.filter.return_value = qs
    return SimpleNamespace(
        event=SimpleNamespace(reviews=reviews),
        context={"request": SimpleNamespace(user=user)},
    )


def test_V2_212_C2_branch_L119_true_already_reviewed_raises():
    user = SimpleNamespace(pk=10)
    submission = SimpleNamespace(code="SUB1")
    serializer = _make_serializer_stub(user=user, exists_result=True)

    with pytest.raises(
        ValidationError, match="You have already reviewed this submission."
    ):
        ReviewWriteSerializer.validate_submission(serializer, submission)

    serializer.event.reviews.filter.assert_called_once_with(
        user=user, submission=submission
    )


def test_V2_212_C2_branch_L119_false_not_reviewed_returns_value():
    user = SimpleNamespace(pk=10)
    submission = SimpleNamespace(code="SUB2")
    serializer = _make_serializer_stub(user=user, exists_result=False)

    result = ReviewWriteSerializer.validate_submission(serializer, submission)

    assert result is submission
    serializer.event.reviews.filter.assert_called_once_with(
        user=user, submission=submission
    )
