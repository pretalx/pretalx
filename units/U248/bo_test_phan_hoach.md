# U248 · `get_field_label` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 839–847)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U248_get_field_label.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| field_key | P1: có trong cfp_field_labels ('title'); P2: là field của model ('abstract'); P3: không phải field | P4: chuỗi rỗng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U248-BB-01 | field_key: P1 | - | get_field_label('title', Submission) | 'Title' (nhãn từ cfp_field_labels, không phải verbose_name) | Đúng như kết quả mong đợi | Pass |
| U248-BB-02 | field_key: P2 | - | get_field_label('abstract', Submission) | Submission._meta.get_field('abstract').verbose_name | Đúng như kết quả mong đợi | Pass |
| U248-BB-03 | field_key: P3 | - | get_field_label('foo_bar_baz', Submission) | 'Foo Bar Baz' | Đúng như kết quả mong đợi | Pass |
| U248-BB-04 | field_key: P4 | - | get_field_label('', Submission) | '' (FieldDoesNotExist bị bắt) | Đúng như kết quả mong đợi | Pass |
