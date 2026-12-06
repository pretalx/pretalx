# Kiểm thử Hộp đen hợp nhất — V2-237 (`CssField.clean`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_237_CssField_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value (list [upload, text]) | P1: [None,''] (rỗng); P2: [UploadedFile css,'']; P3: [None,'css mới']; P4: [None, text trùng _current_text]; P5: [False,''] (xoá file) | P6: không phải list (vd 'abc') |
| Required | P1: False; P2: True | — |
| _current_text (CSS hiện có) | P1: ''; P2: 'body{color:red}' | — |
| Nội dung CSS | P1: CSS hợp lệ | P2: CSS sai cú pháp / bị cấm bởi validate_css |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-237-BB-01` | Phân hoạch | value: P1; required: P1; _current_text: P1 | CssField(required=False), _current_text='' | value=[None,''] | trả None; _needs_validation_tail=True và validate(None) không raise | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-02` | Phân hoạch | value: P1; required: P2 | CssField(required=True) | value=[None,''] | ValidationError 'This field is required.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-03` | Phân hoạch | value: P2; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [SimpleUploadedFile('a.css', b'body{color:red}'), ''] | trả chính upload đó | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-04` | Phân hoạch | value: P3; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [None,'body{color:blue}'] | trả ContentFile name='custom.css', nội dung b'body{color:blue}' | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-05` | Phân hoạch | value: P4; _current_text: P2 | _current_text='body{color:red}' | [None,'body{color:red}\r\n'] | trả None (text sau chuẩn hoá trùng hiện tại) | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-06` | Phân hoạch | value: P5; _current_text: P1 | _current_text='' | [False,''] | trả False | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-07` | Phân hoạch | value: P3; nội dung CSS: P2 | _current_text='' | [None,'body{color:}'] | ValidationError (thông điệp dòng đầu của lỗi cssutils) | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-08` | Phân hoạch | value: P6 | - | value='abc' | ValidationError 'Enter a list of values.' | Đúng như kết quả mong đợi | **Pass** |
