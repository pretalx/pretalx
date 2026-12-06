# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-213` (`ReviewSerializer.to_representation`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_213_ReviewSerializer_to_representation.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._hide_reviewer_identity | P1: True (ẩn danh tính người đánh giá); P2: False (giữ nguyên "user") | — |
| Instance | P1: super().to_representation(instance) trả về dict có khóa "user"; P2: dict không có khóa "user" | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-213-BB-01` | Phân hoạch | _hide_reviewer_identity: P1; instance: P1 | super().to_representation trả về {"id": 1, "user": "alice", "score": 5} | serializer.to_representation(instance) với _hide_reviewer_identity=True | Trả về {"id": 1, "score": 5} (đã loại bỏ "user") | Đúng như kết quả mong đợi | **Pass** |
| `V2-213-BB-02` | Phân hoạch | _hide_reviewer_identity: P1; instance: P2 | super().to_representation trả về {"id": 1, "score": 5} (không có "user") | serializer.to_representation(instance) với _hide_reviewer_identity=True | Không lỗi KeyError, trả về {"id": 1, "score": 5} | Đúng như kết quả mong đợi | **Pass** |
| `V2-213-BB-03` | Phân hoạch | _hide_reviewer_identity: P2; instance: P1 | super().to_representation trả về {"id": 1, "user": "alice", "score": 5} | serializer.to_representation(instance) với _hide_reviewer_identity=False | Trả về {"id": 1, "user": "alice", "score": 5} (giữ nguyên "user") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_213_ReviewSerializer_to_representation.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_213_ReviewSerializer_to_representation.py
"""V2-213 (ReviewSerializer.to_representation) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._hide_reviewer_identity, instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer

pytestmark = pytest.mark.unit

def _make_serializer(hide_identity):
    serializer = ReviewSerializer.__new__(ReviewSerializer)
    serializer._hide_reviewer_identity = hide_identity
    return serializer

def test_V2_213_BB_01(monkeypatch):
    monkeypatch.setattr(
        ReviewWriteSerializer,
        "to_representation",
        MagicMock(return_value={"id": 1, "user": "alice", "score": 5}),
    )
    serializer = _make_serializer(hide_identity=True)

    result = serializer.to_representation(SimpleNamespace(pk=1))

    assert result == {"id": 1, "score": 5}

def test_V2_213_BB_02(monkeypatch):
    monkeypatch.setattr(
        ReviewWriteSerializer,
        "to_representation",
        MagicMock(return_value={"id": 1, "score": 5}),
    )
    serializer = _make_serializer(hide_identity=True)

    result = serializer.to_representation(SimpleNamespace(pk=1))

    assert result == {"id": 1, "score": 5}

def test_V2_213_BB_03(monkeypatch):
    monkeypatch.setattr(
        ReviewWriteSerializer,
        "to_representation",
        MagicMock(return_value={"id": 1, "user": "alice", "score": 5}),
    )
    serializer = _make_serializer(hide_identity=False)

    result = serializer.to_representation(SimpleNamespace(pk=1))

    assert result == {"id": 1, "user": "alice", "score": 5}
```
