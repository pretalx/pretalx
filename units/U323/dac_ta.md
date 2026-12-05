### U323 `DeleteAccountView.post`
`cfp/views/user.py:634-642` · phương thức tĩnh (view) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `POST["really"]` | request | str | có giá trị (đã tick xác nhận); không có / rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có xác nhận | Tài khoản bị vô hiệu hóa, người dùng bị đăng xuất, thông báo "Your account has now been deleted.", chuyển về trang chủ sự kiện |
| Không có xác nhận | Thông báo lỗi "Are you really sure? Please tick the box", chuyển về trang tài khoản kèm `?really` |
