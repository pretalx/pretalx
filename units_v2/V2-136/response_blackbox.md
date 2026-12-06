# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-136` (`ScheduleViewSet.get_queryset`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_136_ScheduleViewSet_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: None; P2: có event với current_schedule khác None; P3: có event với current_schedule là None | Không áp dụng |
| Self.request.user.has_perm('schedule.orga_view_schedule', self.event) | P1: True (quyền organiser); P2: False (người dùng thường) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-136-BB-01` | Phân hoạch | self.event: P1 (None) | self.event = None, self.queryset = default_qs | ScheduleViewSet.get_queryset(view) | Trả về default_qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-02` | Phân hoạch | self.event: P2; has_perm: P1 (True) | event.current_schedule.pk = 5, has_perm = True | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-03` | Phân hoạch | self.event: P2; has_perm: P2 (False) | event.current_schedule.pk = 5, has_perm = False | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.filter(pk=5) | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-04` | Phân hoạch | self.event: P3 (current_schedule=None); has_perm: P2 (False) | event.current_schedule = None, has_perm = False | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.filter(pk=None) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_136_ScheduleViewSet_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_136_ScheduleViewSet_get_queryset.py
"""V2-136 (ScheduleViewSet.get_queryset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.request.user.has_perm('schedule.orga_view_schedule', self.event)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.api.views.schedule import ScheduleViewSet

def _make_view(*, event, has_perm=False, queryset="default_qs"):
    user = SimpleNamespace(has_perm=MagicMock(return_value=has_perm))
    return SimpleNamespace(
        event=event,
        queryset=queryset,
        request=SimpleNamespace(user=user),
    )

def test_V2_136_BB_01_no_event_returns_default_queryset():
    view = _make_view(event=None, queryset="default_qs")
    assert ScheduleViewSet.get_queryset(view) == "default_qs"

def test_V2_136_BB_02_event_with_orga_perm_returns_all():
    schedules = SimpleNamespace(
        all=MagicMock(return_value="all_schedules"),
        filter=MagicMock(return_value="filtered"),
    )
    event = SimpleNamespace(current_schedule=SimpleNamespace(pk=5), schedules=schedules)
    view = _make_view(event=event, has_perm=True)
    assert ScheduleViewSet.get_queryset(view) == "all_schedules"
    view.request.user.has_perm.assert_called_once_with("schedule.orga_view_schedule", event)
    schedules.filter.assert_not_called()

def test_V2_136_BB_03_event_without_perm_filters_current_schedule():
    schedules = SimpleNamespace(
        all=MagicMock(return_value="all_schedules"),
        filter=MagicMock(return_value="current_only"),
    )
    event = SimpleNamespace(current_schedule=SimpleNamespace(pk=5), schedules=schedules)
    view = _make_view(event=event, has_perm=False)
    assert ScheduleViewSet.get_queryset(view) == "current_only"
    schedules.filter.assert_called_once_with(pk=5)

def test_V2_136_BB_04_event_without_perm_and_no_current_schedule():
    schedules = SimpleNamespace(
        all=MagicMock(return_value="all_schedules"),
        filter=MagicMock(return_value="empty_qs"),
    )
    event = SimpleNamespace(current_schedule=None, schedules=schedules)
    view = _make_view(event=event, has_perm=False)
    assert ScheduleViewSet.get_queryset(view) == "empty_qs"
    schedules.filter.assert_called_once_with(pk=None)
```
