# U026 · `InfoStep.done` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 218–287)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U026_InfoStep_done.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.access_code | P1: None; P2: có SubmitterAccessCode | - | không có biên số – chỉ phân hoạch |
| Input [self, request, draft] → form.instance._state.adding | P1: True (submission mới); P2: False (đã có, ví dụ draft) | - | không có biên số – chỉ phân hoạch |
| draft | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| Input [self, request, draft] → submission.state (khi đã tồn tại) | P1: draft; P2: submitted | - | không có biên số – chỉ phân hoạch |
| _resources_enabled + formset | P1: tắt; P2: bật, formset hợp lệ (thêm/sửa/xóa); P3: bật, formset không hợp lệ | - | không có biên số – chỉ phân hoạch |
| resource_form | P1: DELETE và có pk; P2: DELETE nhưng chưa pk; P3: has_changed; P4: không đổi | - | không có biên số – chỉ phân hoạch |
| user.email_verification_state | P1: UNVERIFIED; P2: VERIFIED | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U026-BB-01 | request.access_code: P1; form.instance._state.adding: P1; draft: P1; _resources_enabled + formset: P2; resource_form: P3; user.email_verification_state: P2 | cfp session có dữ liệu info hợp lệ (submission mới), user VERIFIED, resources bật, formset có 1 form mới (link 'https://a') | done(request) | create_submission gọi với state=SUBMITTED, speakers=[user], send_initial_mails=True; tạo Resource mới với submission = submission vừa tạo; request.submission gán; message 'Congratulations, you’ve submitted your proposal! You can continue to make changes to it up to the submission deadline...' | Đúng như kết quả mong đợi | Pass |
| U026-BB-02 | request.access_code: P2; form.instance._state.adding: P1; draft: P2; _resources_enabled + formset: P1; user.email_verification_state: P1 | request.access_code = code 'XYZ'; submission mới; user UNVERIFIED; resources tắt | done(request, draft=True) | form.instance.access_code == code XYZ (chưa redeem ở bước này); Submission state=DRAFT, send_initial_mails=False; message 'Your draft has been saved. Confirm your email address to continue.' | Đúng như kết quả mong đợi | Pass |
| U026-BB-03 | request.access_code: P1; form.instance._state.adding: P2; draft: P1; submission.state (khi đã tồn tại): P1; _resources_enabled + formset: P2; resource_form: P1; user.email_verification_state: P1 | submission draft đã tồn tại, additional_speaker=['a@x.org']; user UNVERIFIED; resources bật, formset có form DELETE=True cho resource pk=7 | done(request) | submit_draft(submission, user=user, invite_addresses=['a@x.org']) được gọi; Resource pk=7 bị xóa khỏi DB; message 'Congratulations, you’ve submitted your proposal! Confirm your email address to continue.' | Đúng như kết quả mong đợi | Pass |
| U026-BB-04 | request.access_code: P1; form.instance._state.adding: P2; draft: P2; submission.state (khi đã tồn tại): P2; _resources_enabled + formset: P3; user.email_verification_state: P2 | submission đã submitted; user VERIFIED; resources bật, formset không hợp lệ (URL sai) | done(request, draft=True) | apply_invite_addresses(submission, emails, sender=user) được gọi, không gọi submit_draft; không lưu resource nào; message 'Your draft was saved. You can continue to edit it as long as the CfP is open.' | Đúng như kết quả mong đợi | Pass |
| U026-BB-05 | request.access_code: P1; form.instance._state.adding: P1; draft: P1; _resources_enabled + formset: P2; resource_form: P2; user.email_verification_state: P2 | submission mới; resources bật, formset có form DELETE=True nhưng chưa có pk | done(request) | Submission được tạo; không xóa/tạo resource nào cho form này | Đúng như kết quả mong đợi | Pass |
| U026-BB-06 | request.access_code: P1; form.instance._state.adding: P1; draft: P1; _resources_enabled + formset: P2; resource_form: P4; user.email_verification_state: P2 | submission mới; resources bật, formset có form không thay đổi (has_changed False) | done(request) | Submission được tạo; không tạo resource nào | Đúng như kết quả mong đợi | Pass |
