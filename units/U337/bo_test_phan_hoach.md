# U337 · `TableFilter.template_name` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 133–135)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U337_TableFilter_template_name.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → control | P1: RANGE ('range'); P2: khác (multi/choice/boolean/search) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U337-BB-01 | control: P1 | lớp filter có control='range' | table_filter.template_name | 'common/tables/controls/range.html' | Đúng như kết quả mong đợi | Pass |
| U337-BB-02 | control: P2 | TableFilter mặc định (control='multi') | table_filter.template_name | 'common/tables/controls/widget.html' | Đúng như kết quả mong đợi | Pass |
