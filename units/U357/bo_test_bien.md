# U357 · `ReviewAssignImportForm.clean_import_file` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 243–249)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U357_ReviewAssignImportForm_clean_import_file.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U357-BB-05 | Biên | kích thước: 2 byte '{}' | như trên | nội dung '{}' | Trả về {} (không lỗi ở bước này) | Đúng như kết quả mong đợi | Pass |
| U357-BB-06 | Cận biên | kích thước: 1 byte '{' | như trên | nội dung '{' | ValidationError 'Cannot parse JSON file.' | Đúng như kết quả mong đợi | Pass |
