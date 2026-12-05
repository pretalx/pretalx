# U325 · `CssField.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 214–220)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U325_CssField_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `value (list [upload, text])`, `required`, `_current_text (CSS hiện có)`, `nội dung CSS`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value (list [upload, text]) | P1: [None,''] (rỗng); P2: [UploadedFile css,'']; P3: [None,'css mới']; P4: [None, text trùng _current_text]; P5: [False,''] (xoá file) | P6: không phải list (vd 'abc') | không có biên số – chỉ phân hoạch |
| required | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| _current_text (CSS hiện có) | P1: ''; P2: 'body{color:red}' | - | không có biên số – chỉ phân hoạch |
| nội dung CSS | P1: CSS hợp lệ | P2: CSS sai cú pháp / bị cấm bởi validate_css | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U325-BB-01 | value: P1; required: P1; _current_text: P1 | CssField(required=False), _current_text='' | value=[None,''] | trả None; _needs_validation_tail=True và validate(None) không raise | Đúng như kết quả mong đợi | Pass |
| U325-BB-02 | value: P1; required: P2 | CssField(required=True) | value=[None,''] | ValidationError 'This field is required.' | Đúng như kết quả mong đợi | Pass |
| U325-BB-03 | value: P2; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [SimpleUploadedFile('a.css', b'body{color:red}'), ''] | trả chính upload đó | Đúng như kết quả mong đợi | Pass |
| U325-BB-04 | value: P3; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [None,'body{color:blue}'] | trả ContentFile name='custom.css', nội dung b'body{color:blue}' | Đúng như kết quả mong đợi | Pass |
| U325-BB-05 | value: P4; _current_text: P2 | _current_text='body{color:red}' | [None,'body{color:red}\r\n'] | trả None (text sau chuẩn hoá trùng hiện tại) | Đúng như kết quả mong đợi | Pass |
| U325-BB-06 | value: P5; _current_text: P1 | _current_text='' | [False,''] | trả False | Đúng như kết quả mong đợi | Pass |
| U325-BB-07 | value: P3; nội dung CSS: P2 | _current_text='' | [None,'body{color:}'] | ValidationError (thông điệp dòng đầu của lỗi cssutils) | Đúng như kết quả mong đợi | Pass |
| U325-BB-08 | value: P6 | - | value='abc' | ValidationError 'Enter a list of values.' | Đúng như kết quả mong đợi | Pass |
