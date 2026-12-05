# U309 · `Submission.integer_uuid` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 508–529)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U309_Submission_integer_uuid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `độ dài code`, `giá trị mỗi ký tự (chỉ số)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `ký tự trong code`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `độ dài code` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | len: 0, 1, 5, 6, 7 | Xét biên mạnh (OFAT) |
| `giá trị mỗi ký tự (chỉ số)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 'A'=0 (min), 'B'=1, '6'=32, '0'=33 (max) | Xét biên mạnh (OFAT) |
| `ký tự trong code` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U309-BB-05 | Biên | giá trị ký tự: min 'A'=0 | - | code='AAAAAA' | 0 | Đúng như kết quả mong đợi | Pass |
| U309-BB-06 | Biên | giá trị ký tự: max '0'=33 | - | code='000000' | 34**6-1 = 1544804415 (< 2**31-1) | Đúng như kết quả mong đợi | Pass |
| U309-BB-07 | Biên | độ dài: len=0 (P2) | - | code='' | 0 (trùng với 'AAAAAA') [NGHI LỖI: không duy nhất với code rỗng/khác độ dài] | XFAIL (NGHI LỖI: không duy nhất với code rỗng/khác độ dài) | XFAIL |
| U309-BB-08 | Cận biên | giá trị ký tự: min+1 | - | code='AAAAAB' | 1 | Đúng như kết quả mong đợi | Pass |
| U309-BB-09 | Cận biên | giá trị ký tự: max-1 | - | code='000006' | 1544804414 | Đúng như kết quả mong đợi | Pass |
| U309-BB-10 | Cận biên | độ dài: len=7 (P3) | - | code='0000000' | 34**7-1 = 52523350143 > 2**31-1 [NGHI LỖI: vượt giới hạn int32 Engelsystem] | XFAIL (NGHI LỖI: vượt giới hạn int32 Engelsystem) | XFAIL |
| U309-BB-11 | Cận biên | độ dài: len=5 (P2) | - | code='BAAAA' | 34**4 = 1336336 | Đúng như kết quả mong đợi | Pass |
