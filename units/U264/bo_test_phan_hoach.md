# U264 · `SubmissionConfirmView.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U264_SubmissionConfirmView_dispatch.py`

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
