# V2-217 · `ActivityLogMixin.log` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/mixins.py` (dòng 130–142)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_217_ActivityLogMixin_log.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.user` | P1: đã đăng nhập (`is_anonymous=False`) và có quyền `self.log_permission` trên `self.event` (`has_perm == True`) | P2: ẩn danh (`is_anonymous=True`) → `PermissionDenied`; P3: đã đăng nhập nhưng không có quyền (`has_perm == False`) → `PermissionDenied` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-217-BB-01 | request.user: P1 | `user.is_anonymous=False`, `has_perm` trả về `True`; stub `get_object`, `paginate_queryset`, `ActivityLogSerializer`, `get_paginated_response` | `ActivityLogMixin.log(view_stub, request)` | Gọi đúng chuỗi truy vấn `logged_actions().select_related("person", "event")`, phân trang, serialize và trả về response phân trang | Đúng như kết quả mong đợi | Pass |
| V2-217-BB-02 | request.user: P2 | `user.is_anonymous=True` | `ActivityLogMixin.log(view_stub, request)` | Ném `exceptions.PermissionDenied`, không gọi `get_object` | Đúng như kết quả mong đợi | Pass |
| V2-217-BB-03 | request.user: P3 | `user.is_anonymous=False`, `has_perm` trả về `False` | `ActivityLogMixin.log(view_stub, request)` | Ném `exceptions.PermissionDenied`, không gọi `get_object` | Đúng như kết quả mong đợi | Pass |
