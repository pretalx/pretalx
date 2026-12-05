# V2-282 · `has_event_access_perm` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 153–157)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_282_has_event_access_perm.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.user` (quyền `has_perm`) | P1: có quyền (`has_perm` trả về `True`) → trả về `True`; P2: không có quyền (`has_perm` trả về `False`) → kiểm tra `get_event_access_user(request)` | không có | không có biên số – chỉ phân hoạch |
| `request` (trạng thái `get_event_access_user(request)`, khi `request.user` không có quyền) | P1: trả về user có quyền → `True`; P2: trả về user không có quyền → `False`; P3: trả về `None` → `False` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-282-BB-01 | `request.user`: P1 | `request.user.has_perm` trả về `True` | `has_event_access_perm(request, "event.view", obj)` | Trả về `True`, không gọi `get_event_access_user` | Đúng như kết quả mong đợi | Pass |
| V2-282-BB-02 | `request.user`: P2; `get_event_access_user`: P1 | `request.user.has_perm` trả về `False`; `get_event_access_user` trả về user có `has_perm=True` | `has_event_access_perm(request, "event.view", obj)` | Trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-282-BB-03 | `request.user`: P2; `get_event_access_user`: P2 | `request.user.has_perm` trả về `False`; `get_event_access_user` trả về user có `has_perm=False` | `has_event_access_perm(request, "event.view", obj)` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
| V2-282-BB-04 | `request.user`: P2; `get_event_access_user`: P3 | `request.user.has_perm` trả về `False`; `get_event_access_user` trả về `None` | `has_event_access_perm(request, "event.view", obj)` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
