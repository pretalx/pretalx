### U184 `TableExportForm._get_ordering`
`common/forms/exports.py:163-170` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `ordering` trong dữ liệu gửi lên | request | list | có; không có |
| thứ tự của cấu hình đã lưu | DB | list hoặc rỗng | cấu hình đã lưu; cấu hình mới |
| `initial["ordering"]` | tham số | list hoặc rỗng | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form được gửi có `ordering` | Thứ tự được gửi |
| Có cấu hình đã lưu | Thứ tự đã lưu |
| Còn lại | Thứ tự trong giá trị khởi tạo, hoặc rỗng |
| Luôn luôn | Danh sách được bảng chuẩn hóa (`table.resolve_ordering`) trước khi trả về |
