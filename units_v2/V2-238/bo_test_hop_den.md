# Bộ kiểm thử Hộp đen hợp nhất — V2-238 (`CssField.has_changed`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_238_CssField_has_changed.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `disabled`, `data[0] (upload)`, `data[1] (text) so với text của initial`, `data`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `disabled` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| `data[0] (upload)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None; P2: khác None (UploadedFile hoặc False) | - | không có biên số – chỉ phân hoạch |
| `data[1] (text) so với text của initial` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: giống sau chuẩn hoá; P2: khác | - | không có biên số – chỉ phân hoạch |
| `data` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: list 2 phần tử; P2: None/[] -> (None,'') | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U269-BB-01` | Phân hoạch | disabled: P1; data: P1 | field.disabled=True | initial=None, data=[upload,'x'] | False | Đúng như kết quả mong đợi | **Pass** |
| `U269-BB-02` | Phân hoạch | disabled: P2; data[0]: P2; data: P1 | disabled=False | initial=None, data=[SimpleUploadedFile('a.css',b''),''] | True | Đúng như kết quả mong đợi | **Pass** |
| `U269-BB-03` | Phân hoạch | disabled: P2; data[0]: P1; data[1]: P2; data: P1 | initial là file chứa 'a{}' | data=[None,'b{}'] | True | Đúng như kết quả mong đợi | **Pass** |
| `U269-BB-04` | Phân hoạch | disabled: P2; data[0]: P1; data[1]: P1; data: P2 | initial=None | data=None | False (data None -> (None,''); upload None và text '' == '' của initial) | Đúng như kết quả mong đợi | **Pass** |
