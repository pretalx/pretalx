# U264 · `SubmissionConfirmView.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U264_SubmissionConfirmView_dispatch.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `request.user`, `quyền submission.is_speaker_submission`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.user | P1: đăng nhập | P2: anonymous | không có biên số – chỉ phân hoạch |
| quyền submission.is_speaker_submission | P1: có | P2: không | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U264-BB-01 | request.user: P1; quyền submission.is_speaker_submission: P1 | user đăng nhập là speaker của submission | GET trang confirm | Gọi super().dispatch → trang confirm | Đúng như kết quả mong đợi | Pass |
| U264-BB-02 | request.user: P2 | - | GET confirm submission (anonymous) | Redirect tới trang login (get_login_redirect) | Đúng như kết quả mong đợi | Pass |
| U264-BB-03 | request.user: P1; quyền submission.is_speaker_submission: P2 | user đăng nhập không là speaker của submission | GET trang confirm | Render 'cfp/event/user_submission_confirm_error.html' (200) | Đúng như kết quả mong đợi | Pass |
