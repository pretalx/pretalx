# V2-136 · `ScheduleViewSet.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 98–106)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_136_ScheduleViewSet_get_queryset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.event` | P1: `None`; P2: có `event` với `current_schedule` khác `None`; P3: có `event` với `current_schedule` là `None` | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.request.user.has_perm("schedule.orga_view_schedule", self.event)` | P1: `True` (quyền organiser); P2: `False` (người dùng thường) | Không áp dụng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-136-BB-01 | `self.event`: P1 (`None`) | `self.event = None`, `self.queryset = default_qs` | `ScheduleViewSet.get_queryset(view)` | Trả về `default_qs` | Đúng như kết quả mong đợi | Pass |
| V2-136-BB-02 | `self.event`: P2; `has_perm`: P1 (`True`) | `event.current_schedule.pk = 5`, `has_perm = True` | `ScheduleViewSet.get_queryset(view)` | Trả về `event.schedules.all()` | Đúng như kết quả mong đợi | Pass |
| V2-136-BB-03 | `self.event`: P2; `has_perm`: P2 (`False`) | `event.current_schedule.pk = 5`, `has_perm = False` | `ScheduleViewSet.get_queryset(view)` | Trả về `event.schedules.filter(pk=5)` | Đúng như kết quả mong đợi | Pass |
| V2-136-BB-04 | `self.event`: P3 (`current_schedule=None`); `has_perm`: P2 (`False`) | `event.current_schedule = None`, `has_perm = False` | `ScheduleViewSet.get_queryset(view)` | Trả về `event.schedules.filter(pk=None)` | Đúng như kết quả mong đợi | Pass |
