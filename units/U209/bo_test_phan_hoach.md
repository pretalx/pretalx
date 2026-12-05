# U209 · `PretalxTable._is_model_field` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 503–512)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U209_PretalxTable__is_model_field.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Meta / Meta.model | P1: có model | P2: không có Meta; P3: Meta không có model | không có biên số – chỉ phân hoạch |
| field_name | P1: field tồn tại trên model; P2: không tồn tại | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U209-BB-01 | Meta / Meta.model: P1; field_name: P1 | Meta.model=Submission | 'title' | True | Đúng như kết quả mong đợi | Pass |
| U209-BB-02 | field_name: P2 | Meta.model=Submission | 'not_a_field' | False | Đúng như kết quả mong đợi | Pass |
| U209-BB-03 | Meta / Meta.model: P2 | lớp bảng không có Meta | 'title' | False | Đúng như kết quả mong đợi | Pass |
| U209-BB-04 | Meta / Meta.model: P3 | Meta không có model | 'title' | False | Đúng như kết quả mong đợi | Pass |
