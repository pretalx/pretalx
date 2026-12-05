# Bộ kiểm thử Hộp đen hợp nhất — V2-237 (`CssField.clean`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_237_CssField_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value (list [upload, text])`, `required`, `_current_text (CSS hiện có)`, `nội dung CSS`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value (list [upload, text])` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: [None,''] (rỗng); P2: [UploadedFile css,'']; P3: [None,'css mới']; P4: [None, text trùng _current_text]; P5: [False,''] (xoá file) | P6: không phải list (vd 'abc') | không có biên số – chỉ phân hoạch |
| `required` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| `_current_text (CSS hiện có)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: ''; P2: 'body{color:red}' | - | không có biên số – chỉ phân hoạch |
| `nội dung CSS` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: CSS hợp lệ | P2: CSS sai cú pháp / bị cấm bởi validate_css | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U325-BB-01` | Phân hoạch | value: P1; required: P1; _current_text: P1 | CssField(required=False), _current_text='' | value=[None,''] | trả None; _needs_validation_tail=True và validate(None) không raise | Đúng như kết quả mong đợi | **Pass** |
| `U325-BB-02` | Phân hoạch | value: P1; required: P2 | CssField(required=True) | value=[None,''] | ValidationError 'This field is required.' | Đúng như kết quả mong đợi | **Pass** |
| `U325-BB-03` | Phân hoạch | value: P2; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [SimpleUploadedFile('a.css', b'body{color:red}'), ''] | trả chính upload đó | Đúng như kết quả mong đợi | **Pass** |
| `U325-BB-04` | Phân hoạch | value: P3; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [None,'body{color:blue}'] | trả ContentFile name='custom.css', nội dung b'body{color:blue}' | Đúng như kết quả mong đợi | **Pass** |
| `U325-BB-05` | Phân hoạch | value: P4; _current_text: P2 | _current_text='body{color:red}' | [None,'body{color:red}\r\n'] | trả None (text sau chuẩn hoá trùng hiện tại) | Đúng như kết quả mong đợi | **Pass** |
| `U325-BB-06` | Phân hoạch | value: P5; _current_text: P1 | _current_text='' | [False,''] | trả False | Đúng như kết quả mong đợi | **Pass** |
| `U325-BB-07` | Phân hoạch | value: P3; nội dung CSS: P2 | _current_text='' | [None,'body{color:}'] | ValidationError (thông điệp dòng đầu của lỗi cssutils) | Đúng như kết quả mong đợi | **Pass** |
| `U325-BB-08` | Phân hoạch | value: P6 | - | value='abc' | ValidationError 'Enter a list of values.' | Đúng như kết quả mong đợi | **Pass** |
