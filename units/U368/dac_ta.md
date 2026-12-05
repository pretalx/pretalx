### U368 `RecoverView.dispatch`
`orga/views/auth.py:126-131` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| token khôi phục | request (URL) | str | khớp người dùng; không khớp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không khớp | Trang báo token không hợp lệ |
| Khớp | Xử lý request bình thường, `self.user` = người dùng tìm được |
