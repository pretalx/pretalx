# U186 · `PretalxTable._validate_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 422–433)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U186_PretalxTable__validate_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| ordering | P1: list trường sortable; P2: rỗng/None | P3: cột không sortable/không tồn tại; P4: cột exempt (pk, actions); P5: trùng cột | số phần tử hợp lệ: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U186-BB-01 | ordering: P1 | title, state sortable | ordering=['state','-title'] | ['state','-title'] | Đúng như kết quả mong đợi | Pass |
| U186-BB-02 | ordering: P2 | - | ordering=[] / ordering=None | [] / None (trả lại nguyên) | Đúng như kết quả mong đợi | Pass |
| U186-BB-03 | ordering: P3 | title sortable | ['unknown','title'] | ['title'] | Đúng như kết quả mong đợi | Pass |
| U186-BB-04 | ordering: P4 | title sortable; pk, actions là exempt | ['pk','title'] | ['title'] | Đúng như kết quả mong đợi | Pass |
| U186-BB-05 | ordering: P5 | - | ['title','-title','state'] | ['title','state'] | Đúng như kết quả mong đợi | Pass |
