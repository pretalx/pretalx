# U236 · `times` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/times.py` (dòng 11–20)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U236_times.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| text | P1: '1'/1 → 'once'; P2: '2'/2 → 'twice'; P3: khác → '{n} times' | P4: None → '' | 0, 1, 2, 3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U236-BB-01 | text: P3 | - | text='many' | Trả về 'many times' | Đúng như kết quả mong đợi | Pass |
| U236-BB-02 | text: P4 | - | text=None | Trả về '' | Đúng như kết quả mong đợi | Pass |
