# U245 · `task_create_mails_for_template` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/tasks.py` (dòng 148–177)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U245_task_create_mails_for_template.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U245-BB-05 | Biên | recipients: 0 | template T tồn tại | template_id=T.pk, recipients=[] | {'count':0,'render_failures':0,'skip_queue':False} | Đúng như kết quả mong đợi | Pass |
| U245-BB-06 | Cận biên | recipients: 1 (ngay trên biên 0); skip_queue P1 | speaker S thuộc event | recipients=[{'speaker_id':S.pk}] | {'count':1,'render_failures':0,'skip_queue':False}; 1 QueuedMail DRAFT; send_draft không gọi | Đúng như kết quả mong đợi | Pass |
