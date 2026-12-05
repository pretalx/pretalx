"""V2-212 (ReviewWriteSerializer.validate_submission) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `value` (kết hợp trạng thái `self.event.reviews` và `self.context["request"].user`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-212 (ReviewWriteSerializer.validate_submission) — Bộ test Phân hoạch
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


def test_V2_212_BB_01():
    user = SimpleNamespace(pk=1)
    submission = SimpleNamespace(code="ABC123")
    serializer = _make_serializer_stub(user=user, exists_result=False)

    result = ReviewWriteSerializer.validate_submission(serializer, submission)

    assert result is submission
    serializer.event.reviews.filter.assert_called_once_with(
        user=user, submission=submission
    )


def test_V2_212_BB_02():
    user = SimpleNamespace(pk=1)
    submission = SimpleNamespace(code="ABC123")
    serializer = _make_serializer_stub(user=user, exists_result=True)

    with pytest.raises(
        ValidationError, match="You have already reviewed this submission."
    ):
        ReviewWriteSerializer.validate_submission(serializer, submission)
