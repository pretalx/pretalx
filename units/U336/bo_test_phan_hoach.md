# U336 · `TableFilter.field` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 125–126)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U336_TableFilter_field.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| _field | P1: chuỗi khác rỗng; P2: None/'' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U336-BB-01 | _field: P1 | - | TableFilter(name='state', field='state__in') | 'state__in' | Đúng như kết quả mong đợi | Pass |
| U336-BB-02 | _field: P2 | - | TableFilter(name='state') | 'state' | Đúng như kết quả mong đợi | Pass |
| U336-BB-03 | _field: P2 | - | TableFilter(name='state', field='') | 'state' | Đúng như kết quả mong đợi | Pass |
