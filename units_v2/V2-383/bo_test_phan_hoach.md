# V2-383 · `cancel_signup` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/signup.py` (dòng 101–110)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_383_cancel_signup.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``submission``, ``user``, `đăng ký đã xác nhận của `user` cho `submission``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
