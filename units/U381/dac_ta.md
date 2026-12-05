### U381 `UserForm.__init__`
`person/interfaces/forms/auth.py:281-303` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request`, `hide_login`, `hide_register`, `no_buttons`, `password_reset_link`, `success_url` | tham số | — | — |
| `orga` | tham số | bool | True; False (mặc định) |
| `event` | kwargs | — | có (bị bỏ); không |

**Output**: form đăng nhập / đăng ký

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu các tùy chọn hiển thị; `is_registration = False` |
| `orga` = False | Không có trường `keep_logged_in` |
| `orga` = True | Có trường `keep_logged_in` |
