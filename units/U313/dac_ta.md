### U313 `SignupMixin.dispatch`
`agenda/views/talk.py:319-326` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user.is_authenticated` | request | bool | True; False |
| `self.submission` | self | `Submission` | bài đang xem |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Chưa đăng nhập | Chuyển hướng tới trang đăng nhập; sau đăng nhập quay về trang công khai của bài, mốc `#signup` |
| Đã đăng nhập | Xử lý tiếp như view thông thường (`dispatch` của lớp cha) |
