# Bộ kiểm thử Hộp đen hợp nhất — V2-392 (`Submission.integer_uuid`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_392_Submission_integer_uuid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `độ dài code` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len: 0, 1, 5, 6, 7.
  - `giá trị mỗi ký tự (chỉ số)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 'A'=0 (min), 'B'=1, '6'=32, '0'=33 (max).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `ký tự trong code`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `ký tự trong code` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: thuộc charset 34 ký tự (A..Z trừ I,O + 3789 + 124560) | P2: ký tự ngoài charset (thường, 'I','O') | Không có biên số – chỉ phân hoạch |
| `độ dài code` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 6 (chuẩn); P2: 0..5 | P3: >=7 (vượt int32) | len: 0, 1, 5, 6, 7 |
| `giá trị mỗi ký tự (chỉ số)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: từ 'A'=0 đến '0'=33 | - | 'A'=0 (min), 'B'=1, '6'=32, '0'=33 (max) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U309-BB-01` | Phân hoạch | ký tự: P1; độ dài: P1; giá trị ký tự: P1 | - | code='ABCDEF' | 1*34^4+2*34^3+3*34^2+4*34+5 = 1336336+78608+3468+136+5 = 1418553 | Đúng như kết quả mong đợi | **Pass** |
| `U309-BB-02` | Phân hoạch | ký tự: P1; độ dài: P2 | - | code='BA' | 34 (1*34 + 0) | Đúng như kết quả mong đợi | **Pass** |
| `U309-BB-03` | Phân hoạch | ký tự: P2 | - | code='abcdef' | Raise KeyError('a') [NGHI LỖI: không xử lý ký tự ngoài charset] | XFAIL (NGHI LỖI: không xử lý ký tự ngoài charset (KeyError)) | **XFAIL** |
| `U309-BB-04` | Phân hoạch | độ dài: P3 | - | code='BAAAAAAA' (8 ký tự) | 34**7 = 52523350144 > 2**31-1 [NGHI LỖI: vượt giới hạn int32 Engelsystem] | XFAIL (NGHI LỖI: vượt giới hạn int32 Engelsystem) | **XFAIL** |
| `U309-BB-05` | Biên | giá trị ký tự: min 'A'=0 | - | code='AAAAAA' | 0 | Đúng như kết quả mong đợi | **Pass** |
| `U309-BB-06` | Biên | giá trị ký tự: max '0'=33 | - | code='000000' | 34**6-1 = 1544804415 (< 2**31-1) | Đúng như kết quả mong đợi | **Pass** |
| `U309-BB-07` | Biên | độ dài: len=0 (P2) | - | code='' | 0 (trùng với 'AAAAAA') [NGHI LỖI: không duy nhất với code rỗng/khác độ dài] | XFAIL (NGHI LỖI: không duy nhất với code rỗng/khác độ dài) | **XFAIL** |
| `U309-BB-08` | Cận biên | giá trị ký tự: min+1 | - | code='AAAAAB' | 1 | Đúng như kết quả mong đợi | **Pass** |
| `U309-BB-09` | Cận biên | giá trị ký tự: max-1 | - | code='000006' | 1544804414 | Đúng như kết quả mong đợi | **Pass** |
| `U309-BB-10` | Cận biên | độ dài: len=7 (P3) | - | code='0000000' | 34**7-1 = 52523350143 > 2**31-1 [NGHI LỖI: vượt giới hạn int32 Engelsystem] | XFAIL (NGHI LỖI: vượt giới hạn int32 Engelsystem) | **XFAIL** |
| `U309-BB-11` | Cận biên | độ dài: len=5 (P2) | - | code='BAAAA' | 34**4 = 1336336 | Đúng như kết quả mong đợi | **Pass** |
