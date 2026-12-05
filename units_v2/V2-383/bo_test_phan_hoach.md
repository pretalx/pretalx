# V2-383 · `cancel_signup` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/signup.py` (dòng 101–110)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_383_cancel_signup.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `submission` | P1: đối tượng đề xuất hợp lệ | | không có biên số – chỉ phân hoạch |
| `user` | P1: người dùng hợp lệ | | không có biên số – chỉ phân hoạch |
| đăng ký đã xác nhận của `user` cho `submission` | P1: không tồn tại (`None`); P2: tồn tại (`signup` hợp lệ) | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-383-BB-01 | `submission`: P1; `user`: P1; đăng ký: P1 | `_lock_submission` trả `locked`; `get_confirmed_signup_for_user(locked, user)` trả `None` | `cancel_signup(submission, user=user)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-383-BB-02 | `submission`: P1; `user`: P1; đăng ký: P2 | `_lock_submission` trả `locked`; `get_confirmed_signup_for_user(locked, user)` trả `signup` | `cancel_signup(submission, user=user)` | `signup.state == AttendeeSignupStates.CANCELED`, gọi `signup.save(update_fields=["state"])`, gọi `signup.log_action(".cancel", person=user)`, trả về `signup` | Đúng như kết quả mong đợi | Pass |
