# U357 · `ReviewAssignImportForm.clean_import_file` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 243–249)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U357_ReviewAssignImportForm_clean_import_file.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| nội dung import_file | P1: JSON hợp lệ (object/list/vô hướng) | P2: file rỗng; P3: JSON sai cú pháp; P4: byte không giải mã UTF-8 | kích thước: 0 byte, 2 byte '{}' (JSON hợp lệ nhỏ nhất dạng object), nom |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U357-BB-01 | nội dung import_file: P1 | form đã bind, cleaned_data['import_file']=file | nội dung '{"alice@x.org": ["ABCDE"]}' | Trả về dict {'alice@x.org': ['ABCDE']} | Đúng như kết quả mong đợi | Pass |
| U357-BB-02 | nội dung import_file: P2 | như trên | nội dung b'' (file rỗng) | ValidationError với thông điệp 'Cannot parse JSON file.' | Đúng như kết quả mong đợi | Pass |
| U357-BB-03 | nội dung import_file: P3 | như trên | nội dung '{"a": [1,' | ValidationError 'Cannot parse JSON file.' (không lộ JSONDecodeError) | Đúng như kết quả mong đợi | Pass |
| U357-BB-04 | nội dung import_file: P4 | như trên | nội dung b'\xc3\x28' | UnicodeDecodeError bị bắt -> ValidationError 'Cannot parse JSON file.' | Đúng như kết quả mong đợi | Pass |
