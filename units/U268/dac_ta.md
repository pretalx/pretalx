### U268 `PretalxAdminEmailHandler.emit`
`common/exceptions.py:110-114` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record` | tham số | `LogRecord` | không có `request`; có `request` với đường dẫn `/500`; đường dẫn khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có request và đường dẫn là `/500` | Không gửi email, trả `None` |
| Còn lại | Gửi email lỗi cho quản trị viên như handler mặc định |
