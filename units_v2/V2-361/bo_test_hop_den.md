# Kiểm thử Hộp đen hợp nhất — V2-361 (`correct_unverified_email`)

- **File nguồn:** `src/pretalx/person/domain/verification.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_361_correct_unverified_email.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.email_verification_state | P1: EmailVerificationState.UNVERIFIED → được phép sửa email | P2: trạng thái khác (ví dụ VERIFIED) → VerificationError |
| Address | P1: email duy nhất (kể cả có chữ hoa / khoảng trắng đầu cuối) → chuẩn hóa lower().strip(), lưu, gửi mail và ghi log | P2: email đã tồn tại (validate_email_unique ném ValidationError) → PendingEmailTakenError |
| Event, orga | P1: mặc định (event=None, orga=False); P2: tường minh (event=<obj>, orga=True) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-361-BB-01` | Phân hoạch | user.email_verification_state: P1; address: P1; event, orga: P1 | transaction.Atomic, validate_email_unique, send_verification_mail được stub | user(state=UNVERIFIED, email="old@example.com"), address="  New@Example.COM  " | user.email == "new@example.com"; gọi user.save(update_fields=["email"]); gọi send_verification_mail(user, KIND_VERIFY, event=None, orga=False, free_pass=True); gọi user.log_action("pretalx.user.email.verification.correct", data={"old_email": "old@example.com", "new_email": "new@example.com"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-02` | Phân hoạch | user.email_verification_state: P1; address: P1; event, orga: P2 | transaction.Atomic, validate_email_unique, send_verification_mail được stub | user(state=UNVERIFIED, email="old@example.com"), address="ok@example.com", event=ev, orga=True | send_verification_mail nhận event=ev, orga=True, free_pass=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-03` | Phân hoạch | user.email_verification_state: P2 | transaction.Atomic được stub | user(state=VERIFIED, email="old@example.com"), address="new@example.com" | Ném VerificationError("Only unverified accounts may correct their address directly"); không lưu/gửi mail | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-04` | Phân hoạch | user.email_verification_state: P1; address: P2 | validate_email_unique ném ValidationError("taken") | user(state=UNVERIFIED, email="old@example.com"), address="taken@example.com" | Ném PendingEmailTakenError với __cause__ là ValidationError; không lưu user, không gửi mail, không ghi log | Đúng như kết quả mong đợi | **Pass** |
