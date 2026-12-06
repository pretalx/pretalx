# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-383` (`cancel_signup`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/signup.py`

Dưới đây là đặc tả Input / Output của unit `cancel_signup` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-383 `cancel_signup`
`submission/domain/signup.py:101-110` · hàm · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | đối tượng đề xuất hợp lệ (được khóa bởi `_lock_submission(submission)`) |
| `user` | tham số từ khóa | `User` | người dùng yêu cầu hủy đăng ký tham dự |
| kết quả `get_confirmed_signup_for_user(locked, user)` | dữ liệu đầu vào | `AttendeeSignup \| None` | `None` (không có đăng ký đã xác nhận); đối tượng `signup` đã xác nhận |

**Output**: `AttendeeSignup | None`

| Điều kiện | Kết quả |
|---|---|
| Không có đăng ký đã xác nhận (`signup` là `None`) | Trả về `None`, không cập nhật hay ghi log |
| Có đăng ký đã xác nhận (`signup` khác `None`) | Trong `transaction.atomic()`: đặt `signup.state = AttendeeSignupStates.CANCELED`, gọi `signup.save(update_fields=["state"])`, gọi `signup.log_action(".cancel", person=user)`, trả về `signup` |
