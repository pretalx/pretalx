### U030 `TableExportForm._get_columns`
`common/forms/exports.py:139-161` · phương thức · CC 17

**Input** (xét theo thứ tự ưu tiên)

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `columns` trong dữ liệu gửi lên | request | list tên cột | có; không có |
| cột của cấu hình đã lưu | DB | list | cấu hình đã lưu; cấu hình mới |
| `self.live_table` | self | bool | xuất từ bảng đang hiển thị; không |
| cột đã lưu trong tùy chọn người dùng | DB | list | có; không |
| các cột của bảng | self | dict | mỗi cột: hiển thị / ẩn; được phép / không được phép xuất; cột `code` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form được gửi có `columns` | Lấy danh sách được gửi |
| Có cấu hình đã lưu | Lấy cột đã lưu |
| Xuất từ bảng đang hiển thị | Lấy các cột đang hiển thị |
| Người dùng có tùy chọn cột | Lấy cột trong tùy chọn |
| Danh sách lấy được rỗng | Dùng cột xuất mặc định của bảng |
| Luôn luôn | Chỉ giữ cột được phép xuất (không bị miễn, không bị loại khỏi xuất, không phải `code`), giữ thứ tự |
