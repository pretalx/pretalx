### V2-142 `SubmissionConfirmView.dispatch`
`cfp/views/user.py:336-343` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user` | request | `User` | vô danh; đã đăng nhập |
| quyền `submission.is_speaker_submission` trên bài | DB | bool | là diễn giả của bài; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Người dùng vô danh | Chuyển hướng tới trang đăng nhập |
| Đã đăng nhập nhưng không phải diễn giả của bài | Trang lỗi xác nhận `user_submission_confirm_error.html` |
| Là diễn giả của bài | Xử lý tiếp như view thông thường |
