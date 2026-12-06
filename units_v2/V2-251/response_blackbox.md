# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-251` (`ActivityLog.detail_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_251_ActivityLog_detail_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: đối tượng có slug (khác None) → trả về URL chi tiết lịch sử sự kiện orga:event.history.detail; P2: None → trả về URL chi tiết log quản trị orga:admin.log.detail | không có |
| Self.pk | P1: số nguyên dương (vd: 1, 42) | P2: None (không khớp regex URL int:pk → NoReverseMatch) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-251-BB-01` | Phân hoạch | self.event: P1; self.pk: P1 | self_stub = SimpleNamespace(event=SimpleNamespace(slug="demo"), pk=42) | ActivityLog.detail_url.func(self_stub) | Bằng reverse("orga:event.history.detail", kwargs={"event": "demo", "pk": 42}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-251-BB-02` | Phân hoạch | self.event: P2; self.pk: P1 | self_stub = SimpleNamespace(event=None, pk=7) | ActivityLog.detail_url.func(self_stub) | Bằng reverse("orga:admin.log.detail", kwargs={"pk": 7}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-251-BB-03` | Phân hoạch | self.event: P2; self.pk: P2 (Invalid) | self_stub = SimpleNamespace(event=None, pk=None) | ActivityLog.detail_url.func(self_stub) | Ném NoReverseMatch | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_251_ActivityLog_detail_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_251_ActivityLog_detail_url.py
"""V2-251 (ActivityLog.detail_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.pk
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.urls import NoReverseMatch, reverse

from pretalx.common.models.log import ActivityLog

pytestmark = pytest.mark.unit

def test_v2_251_bb_01_with_event():
    self_stub = SimpleNamespace(event=SimpleNamespace(slug="demo"), pk=42)
    assert ActivityLog.detail_url.func(self_stub) == reverse(
        "orga:event.history.detail", kwargs={"event": "demo", "pk": 42}
    )

def test_v2_251_bb_02_without_event():
    self_stub = SimpleNamespace(event=None, pk=7)
    assert ActivityLog.detail_url.func(self_stub) == reverse(
        "orga:admin.log.detail", kwargs={"pk": 7}
    )

def test_v2_251_bb_03_invalid_pk_none_raises_no_reverse_match():
    self_stub = SimpleNamespace(event=None, pk=None)
    with pytest.raises(NoReverseMatch):
        ActivityLog.detail_url.func(self_stub)
```
