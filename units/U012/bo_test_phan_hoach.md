# U012 · `bulk_create_drafts` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 62–151)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U012_bulk_create_drafts.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| recipients | P1: rỗng; P2: entry có speaker_id; P3: entry chỉ có user_id; P4: entry có submission_id/slot_id | P5: entry không có speaker_id lẫn user_id → KeyError | số entry: 0, 1, 2 |
| Input [template, recipients, progress] → speaker tìm được | P1: speaker thuộc event; P2: không tìm thấy (khác event/không tồn tại) → bỏ qua | - | không có biên số – chỉ phân hoạch |
| submission_id/slot_id | P1: hợp lệ; P2: không thuộc event → None trong context | - | không có biên số – chỉ phân hoạch |
| render_template_to_mail | P1: thành công | P2: SendMailException → render_failures+1 | render_failures: 0, 1 |
| trùng (speaker, subject, text) | P1: không trùng; P2: trùng → gộp, nối submissions | - | không có biên số – chỉ phân hoạch |
| progress | P1: None; P2: callable | - | không có biên số – chỉ phân hoạch |
| Input [template, recipients, progress] → locale | P1: speaker.effective_locale; P2: có submission → submission.get_email_locale(locale) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U012-BB-01 | recipients: P1; progress: P2 | template của event E | bulk_create_drafts(template, [], progress=Mock()) | ([], 0); không tạo QueuedMail; progress không được gọi | Đúng như kết quả mong đợi | Pass |
| U012-BB-02 | recipients: P2; speaker tìm được: P1; render_template_to_mail: P1; trùng (speaker, subject, text): P1; progress: P1; locale: P1 | speaker S (pk=1) thuộc E, email hợp lệ, effective_locale='en'; template text 'Hi {name}' | [{'speaker_id':1}], progress=None | Trả ([mail], 0); 1 QueuedMail DRAFT, to_speakers={S}; render_template_to_mail gọi với locale='en' | Đúng như kết quả mong đợi | Pass |
| U012-BB-03 | recipients: P3; speaker tìm được: P1; progress: P2 | S.user_id=7, S thuộc E | [{'user_id':7}], progress=Mock() | ([mail gửi S], 0); progress được gọi (1,1) | Đúng như kết quả mong đợi | Pass |
| U012-BB-04 | recipients: P4; speaker tìm được: P1; submission_id/slot_id: P1; locale: P2; trùng (speaker, subject, text): P2 | S (pk=1) có 2 submission sub5, sub6 thuộc E, content_locale='de'; slot pk=8 của sub5 trong schedule của E; template không dùng placeholder submission/slot | [{'speaker_id':1,'submission_id':5,'slot_id':8},{'speaker_id':1,'submission_id':6}] | render_template_to_mail gọi với locale=sub.get_email_locale(S.effective_locale) và context có user, submission (và slot cho entry 1); chỉ 1 mail được lưu; mail.submissions=={sub5,sub6} | Đúng như kết quả mong đợi | Pass |
| U012-BB-05 | recipients: P2; speaker tìm được: P2 | speaker pk=99 thuộc event khác | [{'speaker_id':99}] | ([], 0); không tạo mail | Đúng như kết quả mong đợi | Pass |
| U012-BB-06 | recipients: P4; speaker tìm được: P1; submission_id/slot_id: P2 | S (pk=1) thuộc E; submission pk=500 của event khác | [{'speaker_id':1,'submission_id':500}] | context['submission'] là None (bị get_mail_context loại); mail vẫn tạo, submissions rỗng | Đúng như kết quả mong đợi | Pass |
| U012-BB-07 | recipients: P2; speaker tìm được: P1; render_template_to_mail: P2 | mock render_template_to_mail ném SendMailException | [{'speaker_id':1}] | ([], 1); không tạo mail | Đúng như kết quả mong đợi | Pass |
| U012-BB-08 | recipients: P5 | - | [{'submission_id':5}] | Mong đợi bỏ qua entry không hợp lệ; thực tế KeyError 'user_id' khi dựng user_ids [NGHI LỖI: entry thiếu cả speaker_id và user_id gây KeyError] | XFAIL (NGHI LỖI: entry thiếu speaker_id và user_id gây KeyError) | XFAIL |
| U012-BB-09 | recipients: P5 (speaker_id=0 falsy) | - | [{'speaker_id':0}] | Mong đợi bỏ qua (không speaker); thực tế rẽ sang nhánh user_id → KeyError 'user_id' [NGHI LỖI: speaker_id=0 falsy bị xử lý như thiếu] | XFAIL (NGHI LỖI: speaker_id=0 (falsy) bị xử lý như thiếu -> KeyError 'user_id') | XFAIL |
