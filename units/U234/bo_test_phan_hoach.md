# U234 · `PretalxTable.current_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 362–371)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U234_PretalxTable_current_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.order_by | P1: rỗng/None; P2: các trường asc; P3: các trường desc ('-') | - | số trường: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U234-BB-01 | self.order_by: P2 | order_by=('title','state') | table.current_ordering | [{'column':'title','direction':'asc'},{'column':'state','direction':'asc'}] | Đúng như kết quả mong đợi | Pass |
| U234-BB-02 | self.order_by: P3 | order_by=('-state',) | table.current_ordering | [{'column':'state','direction':'desc'}] | Đúng như kết quả mong đợi | Pass |
