# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-361` (`correct_unverified_email`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/verification.py`

Dưới đây là đặc tả Input / Output của unit `correct_unverified_email` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-361 `correct_unverified_email`
`person/domain/verification.py:270-287` · hàm (@transaction.atomic) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | có `email_verification_state == EmailVerificationState.UNVERIFIED` (hợp lệ) hoặc trạng thái khác (không hợp lệ), thuộc tính `email`, phương thức `save(update_fields=...)` và `log_action(...)` |
| `address` | tham số | `str` | địa chỉ email mới (có thể có chữ hoa/khoảng trắng đầu cuối): chưa trùng lặp (hợp lệ) hoặc đã tồn tại (`validate_email_unique` ném `ValidationError`) |
| `event` | tham số từ khóa (mặc định `None`) | `Event \| None` | sự kiện ngữ cảnh gửi email xác minh |
| `orga` | tham số từ khóa (mặc định `False`) | `bool` | cờ ngữ cảnh orga truyền cho `send_verification_mail` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `user.email_verification_state != EmailVerificationState.UNVERIFIED` | Ném `VerificationError("Only unverified accounts may correct their address directly")` |
| `user` ở trạng thái `UNVERIFIED`, `validate_email_unique` ném `ValidationError` | Ném `PendingEmailTakenError` (giữ nguyên `__cause__` là `ValidationError`), không lưu `user`, không gửi mail, không ghi log |
| `user` ở trạng thái `UNVERIFIED`, `address` hợp lệ và duy nhất | Chuẩn hóa `address = address.lower().strip()`, cập nhật `user.email = address`, gọi `user.save(update_fields=["email"])`, gọi `send_verification_mail(user, KIND_VERIFY, event=event, orga=orga, free_pass=True)`, gọi `user.log_action("pretalx.user.email.verification.correct", data={"old_email": old_email, "new_email": user.email})`, trả về `None` |
