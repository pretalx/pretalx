"""V2-212 (ReviewWriteSerializer.validate_submission) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value (kết hợp trạng thái self.event.reviews và self.context["request"].user)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
