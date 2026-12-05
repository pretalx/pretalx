# U055 · `ReviewDashboard.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 143–212)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U055_ReviewDashboard_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| POST['pending'] | G1: 'on' (pending=True); G2: thiếu (False) | - | không có biên số – chỉ phân hoạch |
| khoá POST | K1: bắt đầu 's-' | K2: không bắt đầu 's-' (bỏ qua) | không có biên số – chỉ phân hoạch |
| giá trị POST['s-<code>'] | A1: 'accept'; A2: 'reject' | A3: giá trị khác (bỏ qua) | không có biên số – chỉ phân hoạch |
| Input [self, request] → submission theo code | S1: tồn tại trong event và state=SUBMITTED | S2: không tồn tại; S3: tồn tại nhưng state khác SUBMITTED | không có biên số – chỉ phân hoạch |
| quyền accept_or_reject_submission trên submission | Q1: có | Q2: không (tính lỗi) | không có biên số – chỉ phân hoạch |
| speaker.user_id của submission được đổi trạng thái | W1: có tài khoản; W2: không có tài khoản (cảnh báo) | - | không có biên số – chỉ phân hoạch |
| số mục hợp lệ (accept+reject) / số lỗi | n_ok>=1 | n_ok=0 | n_ok: 0,1,2; n_error: 0,1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U055-BB-01 | POST['pending']: G2; khoá: K1; giá trị: A1; submission: S1; quyền: Q1; speaker.user_id: W1; số mục hợp lệ: n_ok>=1 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản) | POST s-ABC=accept | ABC.state=ACCEPTED (set_submission_state, orga=True); không có message warning; message success 'Success! 1 proposals were accepted, 0 proposals were rejected.'; 200 render dashboard (super().get) | Đúng như kết quả mong đợi | Pass |
| U055-BB-02 | POST['pending']: G2; khoá: K1; giá trị: A2; submission: S1; quyền: Q1; speaker.user_id: W2 | event E, user orga U có quyền accept/reject; ABC và GHI đều SUBMITTED, cùng speaker 'Anna' không có tài khoản (user_id=None) | POST s-ABC=reject, s-GHI=reject | ABC, GHI.state=REJECTED; message warning 'The following speakers have no account and were not emailed automatically: Anna' (Anna xuất hiện đúng 1 lần, dedupe theo pk); message success 'Success! 0 proposals were accepted, 2 proposals were rejected.' | Đúng như kết quả mong đợi | Pass |
| U055-BB-03 | POST['pending']: G1; khoá: K1; giá trị: A1; submission: S1; quyền: Q1; speaker.user_id: W2 | event E, user orga U có quyền accept/reject; ABC SUBMITTED có speaker 'Anna' không có tài khoản | POST pending=on, s-ABC=accept | ABC.state vẫn SUBMITTED, ABC.pending_state=ACCEPTED (set_pending_state); KHÔNG có message warning (nhánh pending không gom unmailed_speakers); message success '... 1 proposals were accepted, 0 proposals were rejected.' | Đúng như kết quả mong đợi | Pass |
| U055-BB-04 | khoá: K2 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản) | POST x-ABC=accept | Khoá bị bỏ qua; ABC không đổi; message error '... all 0 proposals.' | Đúng như kết quả mong đợi | Pass |
| U055-BB-05 | giá trị: A3 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản) | POST s-ABC=maybe | ABC không đổi; message error 'We were unable to change the state of all 0 proposals.' [NGHI LỖI: không có mục nào được chọn nhưng báo lỗi '0 proposals' gây hiểu nhầm] | Đúng như kết quả mong đợi | Pass |
| U055-BB-06 | submission: S2 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản) | POST s-NOPE=accept | error=1; message error 'We were unable to change the state of all 1 proposals.' | Đúng như kết quả mong đợi | Pass |
| U055-BB-07 | submission: S3 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản); thêm submission DEF state=ACCEPTED | POST s-DEF=reject | DEF không đổi (vẫn ACCEPTED); message error '... all 1 proposals.' | Đúng như kết quả mong đợi | Pass |
| U055-BB-08 | quyền: Q2 | event E; user U chỉ có quyền list_review, không có quyền accept/reject; ABC SUBMITTED | POST s-ABC=accept | ABC không đổi; error=1; message error '... all 1 proposals.' | Đúng như kết quả mong đợi | Pass |
