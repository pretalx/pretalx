# U012 · `bulk_create_drafts` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 62–151)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U012_bulk_create_drafts.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U012-BB-10 | Biên | recipients: 0 | template của event E | bulk_create_drafts(template, []) | ([], 0); không tạo QueuedMail | Đúng như kết quả mong đợi | Pass |
| U012-BB-11 | Biên | recipients: 1 (P2) | speaker S (pk=1) thuộc E, email hợp lệ; template text 'Hi {name}' | [{'speaker_id':1}] | Trả ([mail], 0); 1 QueuedMail DRAFT, to_speakers={S} | Đúng như kết quả mong đợi | Pass |
| U012-BB-12 | Cận biên | dedup: P2 (2 entry trùng) | S có 2 submission sub5, sub6; template không dùng placeholder submission | [{'speaker_id':1,'submission_id':5},{'speaker_id':1,'submission_id':6}] | 1 mail duy nhất; mail.submissions=={sub5,sub6} | Đúng như kết quả mong đợi | Pass |
| U012-BB-13 | Cận biên | render_failures: 1 | mock render_template_to_mail ném SendMailException cho entry đầu | [{'speaker_id':1},{'speaker_id':2}] | ([mail cho speaker 2], 1) | Đúng như kết quả mong đợi | Pass |
