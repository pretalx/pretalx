# U269 · `CssField.has_changed` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 238–242)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U269_CssField_has_changed.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| disabled | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| data[0] (upload) | P1: None; P2: khác None (UploadedFile hoặc False) | - | không có biên số – chỉ phân hoạch |
| data[1] (text) so với text của initial | P1: giống sau chuẩn hoá; P2: khác | - | không có biên số – chỉ phân hoạch |
| data | P1: list 2 phần tử; P2: None/[] -> (None,'') | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U269-BB-01 | disabled: P1; data: P1 | field.disabled=True | initial=None, data=[upload,'x'] | False | Đúng như kết quả mong đợi | Pass |
| U269-BB-02 | disabled: P2; data[0]: P2; data: P1 | disabled=False | initial=None, data=[SimpleUploadedFile('a.css',b''),''] | True | Đúng như kết quả mong đợi | Pass |
| U269-BB-03 | disabled: P2; data[0]: P1; data[1]: P2; data: P1 | initial là file chứa 'a{}' | data=[None,'b{}'] | True | Đúng như kết quả mong đợi | Pass |
| U269-BB-04 | disabled: P2; data[0]: P1; data[1]: P1; data: P2 | initial=None | data=None | False (data None -> (None,''); upload None và text '' == '' của initial) | Đúng như kết quả mong đợi | Pass |
