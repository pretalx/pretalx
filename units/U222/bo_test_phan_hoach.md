# U222 · `validate_resource_link_xor_file` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/validators/resource.py` (dòng 8–14)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U222_validate_resource_link_xor_file.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| link | P1: có; P2: rỗng/None | - | không có biên số – chỉ phân hoạch |
| resource (file) | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U222-BB-01 | link: P1; resource: P2 | - | link='https://x.org', resource=None | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U222-BB-02 | link: P2; resource: P1 | - | link='', resource=<file> | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U222-BB-03 | link: P1; resource: P1 | - | link='https://x.org', resource=<file> | ValidationError 'Please either provide a link or upload a file, you cannot do both!' | Đúng như kết quả mong đợi | Pass |
| U222-BB-04 | link: P2; resource: P2 | - | link=None, resource=None | ValidationError 'Please provide a link or upload a file!' | Đúng như kết quả mong đợi | Pass |
