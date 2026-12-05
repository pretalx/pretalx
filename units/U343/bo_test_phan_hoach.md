# U343 · `CreateOrUpdateView.get_log_action` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 190–191)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U343_CreateOrUpdateView_get_log_action.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.permission_action | P1: 'create'; P2: giá trị khác ('update','delete',None,'Create') | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U343-BB-01 | self.permission_action: P1 | - | permission_action='create' | Trả '.create' | Đúng như kết quả mong đợi | Pass |
| U343-BB-02 | self.permission_action: P2 | - | permission_action='update' / 'delete' / None / 'Create' | Trả '.update' (mọi giá trị khác 'create', phân biệt hoa thường) | Đúng như kết quả mong đợi | Pass |
