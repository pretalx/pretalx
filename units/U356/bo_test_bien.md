# U356 · `task_send_outbox_mails` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/tasks.py` (dòng 181–199)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U356_task_send_outbox_mails.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U356-BB-05 | Biên | mail_pks: 0 | mock send_outbox_mails | mail_pks=[] | send_outbox_mails gọi với mail_pks=[]; trả giá trị của nó | Đúng như kết quả mong đợi | Pass |
| U356-BB-06 | Cận biên | mail_pks: 1 | event E; mock send_outbox_mails trả 1 | event_id=E.pk, mail_pks=[7] | send_outbox_mails gọi với mail_pks=[7]; trả 1 | Đúng như kết quả mong đợi | Pass |
