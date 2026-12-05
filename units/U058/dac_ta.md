### U058 `apply_uploaded_options`
`submission/domain/question.py:42-90` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question` | tham số | `Question` | sự kiện một / nhiều ngôn ngữ |
| `options` | tham số | list (str hoặc i18n) | rỗng; có |
| `replace` | tham số | bool | True; False |
| lựa chọn hiện có | DB | — | trùng / không trùng; cùng / khác vị trí |

**Output**: `None`

| Điều kiện | Kết quả |
|---|---|
| `options` rỗng | Không làm gì |
| `replace` | Xóa mọi câu trả lời và lựa chọn của câu hỏi; tạo lại theo thứ tự, vị trí từ 1 |
| Còn lại | So khớp theo chuỗi (i18n nếu lựa chọn đầu là i18n và sự kiện nhiều ngôn ngữ, không thì theo ngôn ngữ mặc định) |
| — Lựa chọn mới | Tạo với vị trí theo thứ tự và mã định danh duy nhất |
| — Đã có, khác vị trí | Cập nhật vị trí |
| — Đã có, cùng vị trí | Không đổi |
| — Lựa chọn hiện có không nằm trong danh sách | Giữ nguyên |
