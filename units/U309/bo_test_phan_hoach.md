# U309 · `Submission.integer_uuid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 508–529)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U309_Submission_integer_uuid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| ký tự trong code | P1: thuộc charset 34 ký tự (A..Z trừ I,O + 3789 + 124560) | P2: ký tự ngoài charset (thường, 'I','O') | không có biên số – chỉ phân hoạch |
| độ dài code | P1: 6 (chuẩn); P2: 0..5 | P3: >=7 (vượt int32) | len: 0, 1, 5, 6, 7 |
| giá trị mỗi ký tự (chỉ số) | P1: từ 'A'=0 đến '0'=33 | - | 'A'=0 (min), 'B'=1, '6'=32, '0'=33 (max) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U309-BB-01 | ký tự: P1; độ dài: P1; giá trị ký tự: P1 | - | code='ABCDEF' | 1*34^4+2*34^3+3*34^2+4*34+5 = 1336336+78608+3468+136+5 = 1418553 | Đúng như kết quả mong đợi | Pass |
| U309-BB-02 | ký tự: P1; độ dài: P2 | - | code='BA' | 34 (1*34 + 0) | Đúng như kết quả mong đợi | Pass |
| U309-BB-03 | ký tự: P2 | - | code='abcdef' | Raise KeyError('a') [NGHI LỖI: không xử lý ký tự ngoài charset] | XFAIL (NGHI LỖI: không xử lý ký tự ngoài charset (KeyError)) | XFAIL |
| U309-BB-04 | độ dài: P3 | - | code='BAAAAAAA' (8 ký tự) | 34**7 = 52523350144 > 2**31-1 [NGHI LỖI: vượt giới hạn int32 Engelsystem] | XFAIL (NGHI LỖI: vượt giới hạn int32 Engelsystem) | XFAIL |
