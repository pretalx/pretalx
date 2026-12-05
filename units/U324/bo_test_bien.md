# U324 · `ImageField.validate` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U324_ImageField_validate.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U324-BB-07 | Biên | size: max | như trên | size=10485760 | không raise lỗi kích thước | Đúng như kết quả mong đợi | Pass |
| U324-BB-08 | Cận biên | size: max-1 | max_size=10485760 (mặc định) | UploadedFile png, size mock=10485759 | không raise lỗi kích thước | Đúng như kết quả mong đợi | Pass |
| U324-BB-09 | Cận biên | value.size: P2 – max+1=10485761 | như trên | size=10485761 | ValidationError 'Please do not upload files larger than 10.0MB!' (size_warning, filesize(10485760)='10.0MB') | Đúng như kết quả mong đợi | Pass |
