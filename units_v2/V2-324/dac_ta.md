### V2-324 `VerifyView.get_success_url`
`orga/views/auth.py:83-87` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | trùng người đang đăng nhập; khác |
| `verification_next` | phiên | str hoặc không có | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trùng người đăng nhập, có `verification_next` | Giá trị đó (và xóa khỏi phiên) |
| Trùng người đăng nhập, không có | URL danh sách sự kiện |
| Khác người | URL đăng nhập, sau khi đăng nhập về danh sách sự kiện |
