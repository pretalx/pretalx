# Kiểm thử Hộp đen hợp nhất — V2-383 (`cancel_signup`)

- **File nguồn:** `src/pretalx/submission/domain/signup.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_383_cancel_signup.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Submission | P1: đối tượng đề xuất hợp lệ | — |
| User | P1: người dùng hợp lệ | — |
| Đăng ký đã xác nhận của user cho submission | P1: không tồn tại (None); P2: tồn tại (signup hợp lệ) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-383-BB-01` | Phân hoạch | submission: P1; user: P1; đăng ký: P1 | _lock_submission trả locked; get_confirmed_signup_for_user(locked, user) trả None | cancel_signup(submission, user=user) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-383-BB-02` | Phân hoạch | submission: P1; user: P1; đăng ký: P2 | _lock_submission trả locked; get_confirmed_signup_for_user(locked, user) trả signup | cancel_signup(submission, user=user) | signup.state == AttendeeSignupStates.CANCELED, gọi signup.save(update_fields=["state"]), gọi signup.log_action(".cancel", person=user), trả về signup | Đúng như kết quả mong đợi | **Pass** |
