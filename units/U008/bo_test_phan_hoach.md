# U008 · `SubmissionContent.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 675–746)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U008_SubmissionContent_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, form] → created (form.instance._state.adding) | C1: True (tạo mới); C0: False (sửa) | - | không có biên số – chỉ phân hoạch |
| new_speaker_form | F0: None (khi sửa); F1: hợp lệ có speaker data; F2: hợp lệ không có speaker data | F3: không hợp lệ (vd email sai) | không có biên số – chỉ phân hoạch |
| _questions_form.is_valid() | Q1: True | Q2: False | không có biên số – chỉ phân hoạch |
| _formset (chỉ khi sửa) | R0: None (resources tắt); R1: hợp lệ | R2: không hợp lệ | không có biên số – chỉ phân hoạch |
| create_submission(...) | X1: thành công | X2: ném SubmissionError | không có biên số – chỉ phân hoạch |
| form.scheduling_kwargs() | K0: None; K1: dict (room/start) | - | không có biên số – chỉ phân hoạch |
| Input [self, form] → speaker_form.add_speaker_to(...) | A1: thành công | A2: ném SendMailException | không có biên số – chỉ phân hoạch |
| thay đổi khi sửa (form/questions/formset has_changed) | H1: có ít nhất 1 thay đổi → log; H0: không đổi → không log | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U008-BB-01 | created: C1; new_speaker_form: F2; questions: Q1; create_submission: X1; scheduling_kwargs: K0 | user orga quyền create_submission; event E có submission type mặc định; POST /orga/event/e/submissions/new | title='New', tags=[T1], không speaker | create_submission(submission, user, orga=True, tags=[T1]) → Submission mới; không có speaker; không gọi set_wip_slot; không có message success (messages chỉ có 'edit'); 302 tới submission.orga_urls.base | Đúng như kết quả mong đợi | Pass |
| U008-BB-02 | created: C1; new_speaker_form: F1; questions: Q1; create_submission: X1; add_speaker_to: A1 | user orga quyền create_submission; event E có submission type mặc định; POST /orga/event/e/submissions/new | title='New', speaker-email='s@x.com', speaker-name='S' | Submission tạo; add_speaker_to gọi → submission có 1 speaker 's@x.com'; 302 | Đúng như kết quả mong đợi | Pass |
| U008-BB-03 | created: C0; new_speaker_form: F0; questions: Q1; _formset: R1; scheduling_kwargs: K1; thay đổi: H1 | user orga quyền update_submission; submission ABC title 'Old' chưa có resource; request_resources=True; POST trang ABC; form trả scheduling_kwargs={'room': R1, 'start': 2026-12-10T10:00} | title='New', room=R1, start=2026-12-10T10:00, thêm 1 resource hợp lệ link='https://x.org' | ABC.title='New'; set_wip_slot(ABC, room=R1, start=...) được gọi (slot wip ở R1 10:00); save_related_formset → ABC có 1 resource; message success 'The proposal has been updated!'; ActivityLog '.update' old_data title 'Old', new_data 'New'; 302 tới ABC.orga_urls.base | Đúng như kết quả mong đợi | Pass |
| U008-BB-04 | created: C0; new_speaker_form: F0; questions: Q1; _formset: R0; scheduling_kwargs: K0; thay đổi: H0 | user orga quyền update_submission; submission ABC title 'Old'; request_resources=False; POST trang ABC | POST dữ liệu giống hệt hiện tại, không có trường lịch | Không xử lý formset, không lỗi; set_wip_slot không được gọi; lưu thành công, message success 'The proposal has been updated!'; KHÔNG tạo ActivityLog '.update'; 302 tới ABC.orga_urls.base | Đúng như kết quả mong đợi | Pass |
| U008-BB-05 | new_speaker_form: F3 | user orga quyền create_submission; event E có submission type mặc định; POST /orga/event/e/submissions/new | title='New', speaker-email='not-an-email' | form_invalid → 200; không tạo Submission | Đúng như kết quả mong đợi | Pass |
| U008-BB-06 | questions: Q2; created: C1; new_speaker_form: F2 | user orga quyền create_submission; event E có submission type mặc định; POST /orga/event/e/submissions/new; câu hỏi submission bắt buộc Q1 | title='New', không trả lời Q1 | message error error_saving_changes; 200 (self.get); không tạo Submission | Đúng như kết quả mong đợi | Pass |
| U008-BB-07 | _formset: R2; created: C0 | user orga quyền update_submission; submission ABC title 'Old'; POST trang ABC; request_resources=True | title='New', resource-0-link='not a url' | message error error_saving_changes; 200; ABC.title vẫn 'Old' | Đúng như kết quả mong đợi | Pass |
| U008-BB-08 | create_submission: X2; created: C1 | user orga quyền create_submission; event E có submission type mặc định; POST /orga/event/e/submissions/new; mock create_submission ném SubmissionError('Type invalid') | title='New' | message error 'Type invalid'; self.object=None; 200 form_invalid; transaction rollback | Đúng như kết quả mong đợi | Pass |
| U008-BB-09 | add_speaker_to: A2; created: C1; new_speaker_form: F1 | user orga quyền create_submission; event E có submission type mặc định; POST /orga/event/e/submissions/new; mock add_speaker_to ném SendMailException('fail') | title='New', speaker-email='s@x.com' | Submission vẫn được tạo; message error 'fail'; 302 tới submission.orga_urls.base | Đúng như kết quả mong đợi | Pass |
