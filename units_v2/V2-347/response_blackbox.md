# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-347` (`ReviewSubmissionDelete.action_object_name`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_347_ReviewSubmissionDelete_action_object_name.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object | P1: đối tượng Review tồn tại (truthy); P2: None → trả về "Your review" | Không có |
| Quan hệ self.object.user vs self.request.user | P1: self.object.user != self.request.user → "{name}'s review"; P2: self.object.user == self.request.user → "Your review" | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-347-BB-01` | Phân hoạch | object: P1; user: P1 (!=) | review_user có get_display_name() -> "Alice", request_user là user khác | self.object = Review(user=review_user), self.request.user = request_user | "Alice's review" | Đúng như kết quả mong đợi | **Pass** |
| `V2-347-BB-02` | Phân hoạch | object: P1; user: P2 (==) | same_user dùng cho cả self.object.user và self.request.user | self.object = Review(user=same_user), self.request.user = same_user | "Your review" | Đúng như kết quả mong đợi | **Pass** |
| `V2-347-BB-03` | Phân hoạch | object: P2 (None) | self.object = None | self.object = None, self.request.user = user | "Your review" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_347_ReviewSubmissionDelete_action_object_name.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_347_ReviewSubmissionDelete_action_object_name.py
"""V2-347 (ReviewSubmissionDelete.action_object_name) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, Quan hệ self.object.user vs self.request.user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.views.review import ReviewSubmissionDelete

pytestmark = pytest.mark.unit

def test_V2_347_BB_01_other_users_review_returns_named_review():
    author = SimpleNamespace(pk=1, get_display_name=lambda: "Alice")
    current_user = SimpleNamespace(pk=2, get_display_name=lambda: "Bob")

    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=author)
    view.request = SimpleNamespace(user=current_user)

    assert str(view.action_object_name()) == "Alice's review"

def test_V2_347_BB_02_own_review_returns_your_review():
    same_user = SimpleNamespace(pk=1, get_display_name=lambda: "Alice")

    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=same_user)
    view.request = SimpleNamespace(user=same_user)

    assert str(view.action_object_name()) == "Your review"

def test_V2_347_BB_03_missing_object_returns_your_review():
    view = ReviewSubmissionDelete()
    view.object = None
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))

    assert str(view.action_object_name()) == "Your review"
```
