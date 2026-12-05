# V2-380 · `signed_up_submission_codes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 391–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_380_signed_up_submission_codes.py`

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
