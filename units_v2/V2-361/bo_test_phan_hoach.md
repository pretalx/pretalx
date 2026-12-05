# V2-361 · `correct_unverified_email` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/verification.py` (dòng 270–287)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_361_correct_unverified_email.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``user.email_verification_state``, ``address``, ``event`, `orga``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user.email_verification_state` | P1: `EmailVerificationState.UNVERIFIED` → được phép sửa email | P2: trạng thái khác (ví dụ `VERIFIED`) → `VerificationError` | không có biên số – chỉ phân hoạch (`Enum`) |
| `address` | P1: email duy nhất (kể cả có chữ hoa / khoảng trắng đầu cuối) → chuẩn hóa `lower().strip()`, lưu, gửi mail và ghi log | P2: email đã tồn tại (`validate_email_unique` ném `ValidationError`) → `PendingEmailTakenError` | không có biên số – chỉ phân hoạch |
| `event`, `orga` | P1: mặc định (`event=None, orga=False`); P2: tường minh (`event=<obj>, orga=True`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-361-BB-01 | `user.email_verification_state`: P1; `address`: P1; `event, orga`: P1 | `transaction.Atomic`, `validate_email_unique`, `send_verification_mail` được stub | `user(state=UNVERIFIED, email="old@example.com")`, `address="  New@Example.COM  "` | `user.email == "new@example.com"`; gọi `user.save(update_fields=["email"])`; gọi `send_verification_mail(user, KIND_VERIFY, event=None, orga=False, free_pass=True)`; gọi `user.log_action("pretalx.user.email.verification.correct", data={"old_email": "old@example.com", "new_email": "new@example.com"})` | Đúng như kết quả mong đợi | Pass |
| V2-361-BB-02 | `user.email_verification_state`: P1; `address`: P1; `event, orga`: P2 | `transaction.Atomic`, `validate_email_unique`, `send_verification_mail` được stub | `user(state=UNVERIFIED, email="old@example.com")`, `address="ok@example.com"`, `event=ev`, `orga=True` | `send_verification_mail` nhận `event=ev, orga=True, free_pass=True` | Đúng như kết quả mong đợi | Pass |
| V2-361-BB-03 | `user.email_verification_state`: P2 | `transaction.Atomic` được stub | `user(state=VERIFIED, email="old@example.com")`, `address="new@example.com"` | Ném `VerificationError("Only unverified accounts may correct their address directly")`; không lưu/gửi mail | Đúng như kết quả mong đợi | Pass |
| V2-361-BB-04 | `user.email_verification_state`: P1; `address`: P2 | `validate_email_unique` ném `ValidationError("taken")` | `user(state=UNVERIFIED, email="old@example.com")`, `address="taken@example.com"` | Ném `PendingEmailTakenError` với `__cause__` là `ValidationError`; không lưu `user`, không gửi mail, không ghi log | Đúng như kết quả mong đợi | Pass |
