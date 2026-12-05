### U335 `render_export`
`common/tables/export.py:414-421` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event`, `user` | tham số | `Event`, `User` | — |
| `config["serializer"]` | tham số | str | định dạng có đăng ký; không có |
| `config["serializer_options"]` | tham số | dict hoặc rỗng | — |
| `file` | tham số | đối tượng ghi được | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Định dạng không có | `ExportError("unknown format")` |
| Còn lại | Bảng xuất được dựng theo `config` và quyền của `user`, ghi vào `file` theo múi giờ sự kiện |
