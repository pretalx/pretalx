# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-219` (`ReviewViewSet.get_unversioned_serializer_class`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.method | P1: thuộc SAFE_METHODS ("GET", "HEAD", "OPTIONS") → ReviewSerializer; P2: không thuộc SAFE_METHODS ("POST", "PUT", "PATCH", "DELETE") → ReviewWriteSerializer | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-219-BB-01` | Phân hoạch | self.request.method: P1 | self.request.method = "GET" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-219-BB-02` | Phân hoạch | self.request.method: P1 | self.request.method = "OPTIONS" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-219-BB-03` | Phân hoạch | self.request.method: P2 | self.request.method = "POST" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewWriteSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-219-BB-04` | Phân hoạch | self.request.method: P2 | self.request.method = "PATCH" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewWriteSerializer | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py
"""V2-219 (ReviewViewSet.get_unversioned_serializer_class) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.method
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer

from pretalx.api.views.review import ReviewViewSet

pytestmark = pytest.mark.unit

def _call_with_method(method):
    view = SimpleNamespace(request=SimpleNamespace(method=method))
    return ReviewViewSet.get_unversioned_serializer_class(view)

def test_V2_219_BB_01():
    assert _call_with_method("GET") is ReviewSerializer

def test_V2_219_BB_02():
    assert _call_with_method("OPTIONS") is ReviewSerializer

def test_V2_219_BB_03():
    assert _call_with_method("POST") is ReviewWriteSerializer

def test_V2_219_BB_04():
    assert _call_with_method("PATCH") is ReviewWriteSerializer
```
