# U040 · `SubmitWizard.done` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/wizard.py` (dòng 114–161)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U040_SubmitWizard_done.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cfp_session code đã submit (non-draft) của user | P1: không có | P2: có → redirect | không có biên số – chỉ phân hoạch |
| step chưa hoàn thành | P1: tất cả hoàn thành | P2: có step chưa hoàn thành | không có biên số – chỉ phân hoạch |
| draft | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| cache lock cfp_submit:<session>:<tmpid> | P1: chưa có | P2: đã có (đang submit song song) | không có biên số – chỉ phân hoạch |
| submission_limit sau bước user | P1: không vượt | P2: vượt → ép draft | không có biên số – chỉ phân hoạch |
| ngoại lệ trong step.done | P1: không | P2: có → xóa lock và raise lại | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U040-BB-01 | cfp_session code đã submit (non-draft) của user: P1; step chưa hoàn thành: P1; draft: P1; cache lock cfp_submit:<session>:<tmpid>: P1; submission_limit sau bước user: P1; ngoại lệ trong step.done: P1 | mọi step hoàn thành; chưa có lock; user chưa vượt giới hạn | done(request) | user step done trước, các step khác done(draft=False); cfp_session['code']=submission.code; redirect user_submissions; lock giữ timeout 60s | Đúng như kết quả mong đợi | Pass |
| U040-BB-02 | cfp_session code đã submit (non-draft) của user: P1; step chưa hoàn thành: P1; draft: P2; submission_limit sau bước user: P1; ngoại lệ trong step.done: P1 | mọi step hoàn thành | done(request, draft=True) | Không tạo cache lock; step.done(draft=True); redirect user_submissions | Đúng như kết quả mong đợi | Pass |
| U040-BB-03 | cfp_session code đã submit (non-draft) của user: P2 | cfp_session code 'ABC' trùng submission submitted của user | done(request) | Redirect event.urls.user_submissions; không tạo submission mới | Đúng như kết quả mong đợi | Pass |
| U040-BB-04 | step chưa hoàn thành: P2; draft: P1 | step 'profile' chưa hoàn thành | done(request) | Redirect step.get_step_url(request, query=None) | Đúng như kết quả mong đợi | Pass |
| U040-BB-05 | step chưa hoàn thành: P2; draft: P2 | step 'profile' chưa hoàn thành | done(request, draft=True) | Redirect step url có query draft=1 | Đúng như kết quả mong đợi | Pass |
| U040-BB-06 | draft: P1; cache lock cfp_submit:<session>:<tmpid>: P2 | mọi step hoàn thành; cache đã có key cfp_submit:<sk>:<tmpid> | done(request) | Redirect user_submissions; không gọi step.done | Đúng như kết quả mong đợi | Pass |
| U040-BB-07 | draft: P1; submission_limit sau bước user: P2 | submission_limit=1, user đã có 1 (người dùng vừa đăng nhập ở bước user) | done(request) | messages.error giới hạn; lock bị xóa; các step done(draft=True) → submission ở trạng thái draft | Đúng như kết quả mong đợi | Pass |
| U040-BB-08 | draft: P1; ngoại lệ trong step.done: P2 | InfoStep.done ném RuntimeError | done(request) | cache.delete(lock_key) được gọi; RuntimeError lan ra | Đúng như kết quả mong đợi | Pass |
