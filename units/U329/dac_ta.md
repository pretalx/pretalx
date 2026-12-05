### U329 `SessionValidityMiddleware.login_url`
`common/middleware/security.py:94-97` · phương thức tĩnh · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event` | request | `Event`, rỗng, hoặc không có thuộc tính | có; rỗng / không có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có sự kiện | Chuỗi URL đăng nhập ban tổ chức của sự kiện |
| Không có | URL của `orga:login` |
