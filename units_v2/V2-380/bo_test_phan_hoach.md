# V2-380 · `signed_up_submission_codes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 391–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_380_signed_up_submission_codes.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``user.is_anonymous``, ``event``, `danh sách mã từ `signed_up_submissions_for_user(event, user)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user.is_anonymous` | P1: `True` (người dùng ẩn danh); P2: `False` (người dùng đã đăng nhập) | | không có biên số – chỉ phân hoạch (`bool`) |
| `event` | P1: đối tượng sự kiện hợp lệ | | không có biên số – chỉ phân hoạch |
| danh sách mã từ `signed_up_submissions_for_user(event, user)` | P1: rỗng `[]`; P2: có ≥ 1 mã đề xuất | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-380-BB-01 | `user.is_anonymous`: P1; `event`: P1 | `signed_up_submissions_for_user` được stub | `signed_up_submission_codes(event, user(is_anonymous=True))` | `set()`, không gọi `signed_up_submissions_for_user` | Đúng như kết quả mong đợi | Pass |
| V2-380-BB-02 | `user.is_anonymous`: P2; `event`: P1; mã: P1 | `signed_up_submissions_for_user` trả về danh sách rỗng `[]` | `signed_up_submission_codes(event, user(is_anonymous=False))` | `set()` | Đúng như kết quả mong đợi | Pass |
| V2-380-BB-03 | `user.is_anonymous`: P2; `event`: P1; mã: P2 | `signed_up_submissions_for_user` trả về `["ABC123", "XYZ789"]` | `signed_up_submission_codes(event, user(is_anonymous=False))` | `{"ABC123", "XYZ789"}` | Đúng như kết quả mong đợi | Pass |
