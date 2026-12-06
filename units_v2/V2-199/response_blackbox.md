# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-199` (`reviewer_can_create_tags`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_199_reviewer_can_create_tags.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.active_review_phase | P1: None; P2: có | — |
| Phase.can_tag_submissions | P1: 'create_tags'; P2: 'use_tags' / 'never' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-199-BB-01` | Phân hoạch | active_review_phase: P1 | event không phase active | reviewer_can_create_tags(user, submission) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-199-BB-02` | Phân hoạch | active_review_phase: P2; can_tag_submissions: P1 | phase can_tag_submissions='create_tags' | (user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-199-BB-03` | Phân hoạch | active_review_phase: P2; can_tag_submissions: P2 | can_tag_submissions='use_tags' | (user, submission) | False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_199_reviewer_can_create_tags.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_199_reviewer_can_create_tags.py
"""V2-199 (reviewer_can_create_tags) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [user, obj] → event.active_review_phase, Input [user, obj] → phase.can_tag_submissions
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.contrib.auth.models import AnonymousUser

from pretalx.submission.rules import reviewer_can_create_tags


def _submission(**phase):
    active_phase = SimpleNamespace(**phase) if phase else None
    return SimpleNamespace(event=SimpleNamespace(active_review_phase=active_phase))


@pytest.mark.parametrize(
    "phase, expected",
    [({}, False), ({"can_tag_submissions": "create_tags"}, True), ({"can_tag_submissions": "use_tags"}, False)],
    ids=["V2-199-BB-01", "V2-199-BB-02", "V2-199-BB-03"],
)
def test_reviewer_can_create_tags(phase, expected):
    assert reviewer_can_create_tags(AnonymousUser(), _submission(**phase)) is expected
```
