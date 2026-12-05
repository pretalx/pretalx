# U269 · `CssField.has_changed` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 238–242)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U269_CssField_has_changed.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `disabled`, `data[0] (upload)`, `data[1] (text) so với text của initial`, `data`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
