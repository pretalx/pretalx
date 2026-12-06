# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-332` (`EventDashboardView.reviews_missing`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_332_EventDashboardView_reviews_missing.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Người dùng hiện tại (self.request.user) | P1: thuộc ít nhất 1 nhóm phản biện trong sự kiện; P2: không thuộc nhóm phản biện nào trong sự kiện | Không có |
| Sự kiện hiện tại (self.request.event) | P1: có sự kiện hợp lệ | Không có |
| Số bài chưa đánh giá (unreviewed_submissions_for_user) | P1: có bài chưa đánh giá (lớn hơn 0); P2: không còn bài chưa đánh giá (bằng 0) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-332-BB-01` | Phân hoạch | Vai trò reviewer: P1 (không phải reviewer) | user_reviewer_teams_in_event trả [] | view.reviews_missing | Trả về 0, không gọi unreviewed_submissions_for_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-332-BB-02` | Phân hoạch | Vai trò reviewer: P2; bài chưa review: P1 | user_reviewer_teams_in_event trả [team]; unreviewed_submissions_for_user(...).count() trả 5 | view.reviews_missing | Trả về 5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-332-BB-03` | Phân hoạch | Vai trò reviewer: P2; bài chưa review: P2 | user_reviewer_teams_in_event trả [team]; unreviewed_submissions_for_user(...).count() trả 0 | view.reviews_missing | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_332_EventDashboardView_reviews_missing.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_332_EventDashboardView_reviews_missing.py
"""V2-332 (EventDashboardView.reviews_missing) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.user, self.request.event, unreviewed_submissions_for_user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import dashboard as dashboard_views

from pretalx.orga.views.dashboard import EventDashboardView

pytestmark = pytest.mark.unit

def _make_view():
    view = EventDashboardView()
    view.request = SimpleNamespace(
        user=SimpleNamespace(pk=1),
        event=SimpleNamespace(slug="ev"),
    )
    return view

def test_v2_332_bb_01_not_a_reviewer(monkeypatch):
    """V2-332-BB-01: user không thuộc reviewer team nào -> trả 0, không gọi unreviewed_submissions_for_user."""
    view = _make_view()
    unreviewed_mock = MagicMock()
    monkeypatch.setattr(dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [])
    monkeypatch.setattr(dashboard_views, "unreviewed_submissions_for_user", unreviewed_mock)

    assert view.reviews_missing == 0
    unreviewed_mock.assert_not_called()

def test_v2_332_bb_02_reviewer_with_missing_reviews(monkeypatch):
    """V2-332-BB-02: user là reviewer và có 5 bài chưa review -> trả 5."""
    view = _make_view()
    monkeypatch.setattr(
        dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [SimpleNamespace(pk=10)]
    )
    monkeypatch.setattr(
        dashboard_views,
        "unreviewed_submissions_for_user",
        lambda e, u: SimpleNamespace(count=lambda: 5),
    )

    assert view.reviews_missing == 5

def test_v2_332_bb_03_reviewer_with_zero_missing_reviews(monkeypatch):
    """V2-332-BB-03: user là reviewer và không còn bài chưa review -> trả 0."""
    view = _make_view()
    monkeypatch.setattr(
        dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [SimpleNamespace(pk=10)]
    )
    monkeypatch.setattr(
        dashboard_views,
        "unreviewed_submissions_for_user",
        lambda e, u: SimpleNamespace(count=lambda: 0),
    )

    assert view.reviews_missing == 0
```
