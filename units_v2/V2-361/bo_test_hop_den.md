# Bộ kiểm thử Hộp đen hợp nhất — V2-361 (`correct_unverified_email`)

- **File nguồn:** `src/pretalx/person/domain/verification.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_361_correct_unverified_email.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user.email_verification_state`, `address`, `event, orga`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user.email_verification_state` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: EmailVerificationState.UNVERIFIED → được phép sửa email | P2: trạng thái khác (ví dụ VERIFIED) → VerificationError | không có biên số – chỉ phân hoạch (Enum) |
| `address` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: email duy nhất (kể cả có chữ hoa / khoảng trắng đầu cuối) → chuẩn hóa lower().strip(), lưu, gửi mail và ghi log | P2: email đã tồn tại (validate_email_unique ném ValidationError) → PendingEmailTakenError | không có biên số – chỉ phân hoạch |
| `event, orga` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mặc định (event=None, orga=False); P2: tường minh (event=<obj>, orga=True) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-361-BB-01` | Phân hoạch | user.email_verification_state: P1; address: P1; event, orga: P1 | transaction.Atomic, validate_email_unique, send_verification_mail được stub | user(state=UNVERIFIED, email="old@example.com"), address="  New@Example.COM  " | user.email == "new@example.com"; gọi user.save(update_fields=["email"]); gọi send_verification_mail(user, KIND_VERIFY, event=None, orga=False, free_pass=True); gọi user.log_action("pretalx.user.email.verification.correct", data={"old_email": "old@example.com", "new_email": "new@example.com"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-02` | Phân hoạch | user.email_verification_state: P1; address: P1; event, orga: P2 | transaction.Atomic, validate_email_unique, send_verification_mail được stub | user(state=UNVERIFIED, email="old@example.com"), address="ok@example.com", event=ev, orga=True | send_verification_mail nhận event=ev, orga=True, free_pass=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-03` | Phân hoạch | user.email_verification_state: P2 | transaction.Atomic được stub | user(state=VERIFIED, email="old@example.com"), address="new@example.com" | Ném VerificationError("Only unverified accounts may correct their address directly"); không lưu/gửi mail | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-04` | Phân hoạch | user.email_verification_state: P1; address: P2 | validate_email_unique ném ValidationError("taken") | user(state=UNVERIFIED, email="old@example.com"), address="taken@example.com" | Ném PendingEmailTakenError với __cause__ là ValidationError; không lưu user, không gửi mail, không ghi log | Đúng như kết quả mong đợi | **Pass** |
