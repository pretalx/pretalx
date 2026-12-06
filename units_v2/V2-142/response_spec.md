# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-142` (`SubmissionConfirmView.dispatch`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/views/user.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionConfirmView.dispatch` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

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
