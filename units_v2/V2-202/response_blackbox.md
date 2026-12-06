# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-202` (`ScheduleFeed.get_object`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/feed.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_202_ScheduleFeed_get_object.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.has_perm('schedule.list_schedule', request.event) | P1: True (có quyền xem lịch) → trả về request.event | P2: False (không có quyền xem lịch) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-202-BB-01` | Phân hoạch | has_perm: P1 (True) | request.user.has_perm trả về True | ScheduleFeed.get_object(feed, request) | Trả về đúng đối tượng request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-202-BB-02` | Phân hoạch | has_perm: P2 (False) | request.user.has_perm trả về False | ScheduleFeed.get_object(feed, request) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_202_ScheduleFeed_get_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_202_ScheduleFeed_get_object.py
"""V2-202 (ScheduleFeed.get_object) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.has_perm('schedule.list_schedule', request.event)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404

from pretalx.agenda.views.feed import ScheduleFeed

def test_V2_202_BB_01_has_permission_returns_event():
    event = SimpleNamespace(slug="conf")
    has_perm = MagicMock(return_value=True)
    request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=has_perm))
    feed = SimpleNamespace()

    result = ScheduleFeed.get_object(feed, request)

    assert result is event
    has_perm.assert_called_once_with("schedule.list_schedule", event)

def test_V2_202_BB_02_no_permission_raises_404():
    event = SimpleNamespace(slug="conf")
    has_perm = MagicMock(return_value=False)
    request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=has_perm))
    feed = SimpleNamespace()

    with pytest.raises(Http404):
        ScheduleFeed.get_object(feed, request)
    has_perm.assert_called_once_with("schedule.list_schedule", event)
```
