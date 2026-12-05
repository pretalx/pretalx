# V2-297 · `can_change_event_settings` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/rules.py` (dòng 20–25)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_297_can_change_event_settings.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user` | P1: đã xác thực (`is_anonymous=False`) và có quyền nhóm → `True`; P2: đã xác thực nhưng không có quyền nhóm → `False` | P3: `None` → `False`; P4: ẩn danh (`is_anonymous=True`) → `False` | không có biên số – chỉ phân hoạch |
| `obj` | P1: đối tượng truthy có `obj.event` truthy → kiểm tra quyền qua `check_team_permission` | P2: `None` → `False`; P3: đối tượng không có thuộc tính `event` hoặc `obj.event=None` → `False` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-297-BB-01 | user: P1; obj: P1 | `check_team_permission` trả về `True` | `can_change_event_settings(user=auth_user, obj=stub(event=ev))` | `True` (gọi `check_team_permission(auth_user, ev, "can_change_event_settings")`) | Đúng như kết quả mong đợi | Pass |
| V2-297-BB-02 | user: P2; obj: P1 | `check_team_permission` trả về `False` | `can_change_event_settings(user=auth_user, obj=stub(event=ev))` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-297-BB-03 | user: P3 (`None`); obj: P1 | stub `check_team_permission` | `can_change_event_settings(user=None, obj=stub(event=ev))` | `False`; không gọi `check_team_permission` | Đúng như kết quả mong đợi | Pass |
| V2-297-BB-04 | user: P4 (`is_anonymous=True`); obj: P1 | stub `check_team_permission` | `can_change_event_settings(user=anon_user, obj=stub(event=ev))` | `False`; không gọi `check_team_permission` | Đúng như kết quả mong đợi | Pass |
| V2-297-BB-05 | user: P1; obj: P2 (`None`) | stub `check_team_permission` | `can_change_event_settings(user=auth_user, obj=None)` | `False`; không gọi `check_team_permission` | Đúng như kết quả mong đợi | Pass |
| V2-297-BB-06 | user: P1; obj: P3 (`event=None`) | stub `check_team_permission` | `can_change_event_settings(user=auth_user, obj=stub(event=None))` | `False`; không gọi `check_team_permission` | Đúng như kết quả mong đợi | Pass |
