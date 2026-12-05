### U300 `UserForm._clean_register`
`person/interfaces/forms/auth.py:377-397` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `register_password`, `register_password_repeat` | form | str | khớp; khác |
| `register_email` | form | str | chưa dùng; đã có tài khoản |

**Output**: dữ liệu (các lỗi gắn vào form, có thể đồng thời)

| Điều kiện | Kết quả |
|---|---|
| Mật khẩu khác nhau | Lỗi "mật khẩu không khớp" ở `register_password_repeat` |
| Email đã có tài khoản | Tăng bộ đếm giới hạn tần suất; lỗi "We already have a user with that email address…" ở `register_email` |
