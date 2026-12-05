# U041 · `ProfilePictureField.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 291–350)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U041_ProfilePictureField_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U041-BB-15 | Biên | size: max | size=10485760 | {'action':'upload','file':f} | trả f | Đúng như kết quả mong đợi | Pass |
| U041-BB-16 | Cận biên | size: max-1 | file png hợp lệ, size mock=10485759 | {'action':'upload','file':f} | trả f | Đúng như kết quả mong đợi | Pass |
| U041-BB-17 | Cận biên | file.size: P2 – max+1=10485761 | size=10485761 | {'action':'upload','file':f} | ValidationError 'Please do not upload files larger than 10 MB!' code='invalid' [NGHI LỖI: chuỗi '10 MB' cố định, sai nếu cấu hình files.upload_limit khác 10] | Đúng như kết quả mong đợi | Pass |
