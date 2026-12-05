# U399 · `can_be_removed` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/rules.py` (dòng 85–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U399_can_be_removed.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| obj | P1: submission; P2: None | - | không có biên số – chỉ phân hoạch |
| obj.state | P1: khác DRAFT; P2: DRAFT | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U399-BB-01 | obj: P1; obj.state: P1 | submission state=submitted | can_be_removed(user, obj) | True | Đúng như kết quả mong đợi | Pass |
| U399-BB-02 | obj: P1; obj.state: P2 | state=draft | can_be_removed(user, obj) | False | Đúng như kết quả mong đợi | Pass |
| U399-BB-03 | obj: P2 | - | can_be_removed(user, None) | Falsy (None) – không lỗi | Đúng như kết quả mong đợi | Pass |
