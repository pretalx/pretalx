# U344 · `CRUDView.permission_object` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 520–523)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U344_CRUDView_permission_object.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.is_generic (action ∈ list/create) | P1: True -> get_generic_permission_object(); P2: False -> get_permission_object() (=self.object) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U344-BB-01 | self.is_generic (action ∈ list/create): P1 | Subclass override get_generic_permission_object trả request.event | action='list' | Trả request.event | Đúng như kết quả mong đợi | Pass |
| U344-BB-02 | self.is_generic (action ∈ list/create): P2 | self.object=submission | action='update' (tương tự detail/delete) | Trả submission (get_permission_object) | Đúng như kết quả mong đợi | Pass |
