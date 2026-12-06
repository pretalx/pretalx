# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-137` (`SubmissionViewSet.get_unversioned_serializer_class`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.can_change_submissions | P1: True; P2: False | Không áp dụng |
| Self.is_orga | P1: True; P2: False | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-137-BB-01` | Phân hoạch | can_change_submissions: P1 (True); is_orga: P1 (True) | self = SimpleNamespace(can_change_submissions=True, is_orga=True) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionOrgaSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-137-BB-02` | Phân hoạch | can_change_submissions: P1 (True); is_orga: P2 (False) | self = SimpleNamespace(can_change_submissions=True, is_orga=False) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionOrgaSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-137-BB-03` | Phân hoạch | can_change_submissions: P2 (False); is_orga: P1 (True) | self = SimpleNamespace(can_change_submissions=False, is_orga=True) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionReviewerSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-137-BB-04` | Phân hoạch | can_change_submissions: P2 (False); is_orga: P2 (False) | self = SimpleNamespace(can_change_submissions=False, is_orga=False) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionSerializer | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py
"""V2-137 (SubmissionViewSet.get_unversioned_serializer_class) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.can_change_submissions, self.is_orga
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.api.serializers.submission import (
    SubmissionOrgaSerializer,
    SubmissionReviewerSerializer,
    SubmissionSerializer,
)

from pretalx.api.views.submission import SubmissionViewSet

def test_V2_137_BB_01_can_change_and_is_orga():
    view = SimpleNamespace(can_change_submissions=True, is_orga=True)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionOrgaSerializer

def test_V2_137_BB_02_can_change_only():
    view = SimpleNamespace(can_change_submissions=True, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionOrgaSerializer

def test_V2_137_BB_03_is_orga_only():
    view = SimpleNamespace(can_change_submissions=False, is_orga=True)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionReviewerSerializer

def test_V2_137_BB_04_public_user():
    view = SimpleNamespace(can_change_submissions=False, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionSerializer
```
