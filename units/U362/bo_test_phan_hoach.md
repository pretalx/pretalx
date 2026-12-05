# U362 · `SubmitterAccessCodeTable.value_submission_types` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 83–86)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U362_SubmitterAccessCodeTable_value_submission_types.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| record.submission_types | P1: 0 loại -> []; P2: >=1 loại -> list tên | - | số phần tử: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U362-BB-01 | record.submission_types: P1 | access code không gắn submission type | value_submission_types(record) | [] | Đúng như kết quả mong đợi | Pass |
| U362-BB-02 | record.submission_types: P2 | gắn 'Talk','Workshop','Panel' | value_submission_types(record) | List 3 phần tử là name của 3 loại | Đúng như kết quả mong đợi | Pass |
