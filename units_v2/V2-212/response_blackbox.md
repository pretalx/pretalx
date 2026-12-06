# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-212` (`ReviewWriteSerializer.validate_submission`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_212_ReviewWriteSerializer_validate_submission.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value (kết hợp trạng thái self.event.reviews và self.context["request"].user) | P1: bài nộp chưa được request.user đánh giá trong self.event (exists() == False) | P2: bài nộp đã được request.user đánh giá trong self.event (exists() == True) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-212-BB-01` | Phân hoạch | value: P1 | self.event.reviews.filter(user=u1 | submission=sub1).exists() trả về False | validate_submission(self_stub, sub1) | Trả về sub1 (không lỗi) | **Đúng như kết quả mong đợi** |
| `V2-212-BB-02` | Phân hoạch | value: P2 | self.event.reviews.filter(user=u1 | submission=sub1).exists() trả về True | validate_submission(self_stub, sub1) | Ném ValidationError("You have already reviewed this submission.") | **Đúng như kết quả mong đợi** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_212_ReviewWriteSerializer_validate_submission.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_212_ReviewWriteSerializer_validate_submission.py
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
```
