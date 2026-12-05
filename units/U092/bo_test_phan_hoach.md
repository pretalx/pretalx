# U092 · `PretalxTable._merge_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 518–528)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U092_PretalxTable__merge_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| new_ordering (sau lọc rỗng) | P1: rỗng; P2: 1 phần tử; P3: >1 phần tử | - | 0, 1, 2, 5, 6 |
| saved_ordering (sau lọc rỗng) | P1: rỗng/None; P2: 1 phần tử; P3: >1 phần tử | - | 0, 1, 2, 5, 6 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U092-BB-01 | new_ordering: P2; saved_ordering: P1 | - | new=['a'], saved=None | ['a'] | Đúng như kết quả mong đợi | Pass |
| U092-BB-02 | new_ordering: P3; saved_ordering: P2 | - | new=['a','b'], saved=['c'] | ['a','b'] (new >1 phần tử nên bỏ saved) | Đúng như kết quả mong đợi | Pass |
| U092-BB-03 | new_ordering: P1; saved_ordering: P3 | - | new=None, saved=['a','b'] | [] | Đúng như kết quả mong đợi | Pass |
