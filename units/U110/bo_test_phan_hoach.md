# U110 · `QuestionOrgaForm.clean_options` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 463–482)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U110_QuestionOrgaForm_clean_options.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cleaned_data['options'] (file upload) | P1: None (không upload); P2: file đọc được | P3: file đọc lỗi OSError / không phải UTF-8 | không có biên số – chỉ phân hoạch |
| nội dung file | P1: JSON list các object; P2: JSON list rỗng; P3: JSON nhưng không phải list; P4: JSON list chứa phần tử không phải dict; P5: văn bản thường nhiều dòng | - | không có biên số – chỉ phân hoạch |
| dòng văn bản | P1: có nội dung; P2: dòng trống/chỉ khoảng trắng (bị bỏ) | - | số dòng không rỗng: 0, 1, nhiều |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U110-BB-01 | options (file): P1 | form không upload file | cleaned_data['options']=None | Trả về None | Đúng như kết quả mong đợi | Pass |
| U110-BB-02 | options (file): P2; nội dung file: P1 | - | file '[{"en":"Yes","de":"Ja"},{"en":"No"}]' | Trả về [LazyI18nString({'en':'Yes','de':'Ja'}), LazyI18nString({'en':'No'})] | Đúng như kết quả mong đợi | Pass |
| U110-BB-03 | options (file): P2; nội dung file: P2 | - | file '[]' | Trả về [] (all() trên list rỗng = True) | Đúng như kết quả mong đợi | Pass |
| U110-BB-04 | options (file): P2; nội dung file: P3 | - | file '{"en":"Yes"}' | Fallback tách dòng: trả về ['{"en":"Yes"}'] | Đúng như kết quả mong đợi | Pass |
| U110-BB-05 | options (file): P2; nội dung file: P4 | - | file '["a","b"]' | Fallback tách dòng: trả về ['["a","b"]'] | Đúng như kết quả mong đợi | Pass |
| U110-BB-06 | options (file): P2; nội dung file: P5; dòng văn bản: P1 | - | file 'Red\nGreen\nBlue' | Trả về ['Red','Green','Blue'] | Đúng như kết quả mong đợi | Pass |
| U110-BB-07 | options (file): P2; nội dung file: P5; dòng văn bản: P2 | - | file 'Red\n\n  Green  \nBlue\n' | Trả về ['Red','Green','Blue'] | Đúng như kết quả mong đợi | Pass |
| U110-BB-08 | options (file): P3 | file bytes b'\xff\xfe\x00' | upload file | Raise ValidationError('Could not read file.') | Đúng như kết quả mong đợi | Pass |
