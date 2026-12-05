# V2-170 · `send_outbox_mails` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 175–194)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_170_send_outbox_mails.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-170-BB-05 | Biên | số mail `DRAFT`: 0 (vòng lặp 0 lần) | `mails = []` | `send_outbox_mails(event=ev, mail_pks=[], progress=cb)` | `{"count": 0}`, `send_draft` và `cb` không được gọi | Đúng như kết quả mong đợi | Pass |
| V2-170-BB-06 | Cận biên | số mail `DRAFT`: 1 (vòng lặp 1 lần) | `mails = [mail1]` | `send_outbox_mails(event=ev, mail_pks=[1], progress=cb)` | `{"count": 1}`, `send_draft` gọi 1 lần, `cb` gọi `[(1, 1)]` | Đúng như kết quả mong đợi | Pass |
| V2-170-BB-07 | Cận biên | số mail `DRAFT`: 2 (vòng lặp 2 lần) | `mails = [mail1, mail2]` | `send_outbox_mails(event=ev, mail_pks=[1, 2], progress=cb)` | `{"count": 2}`, `send_draft` gọi 2 lần, `cb` gọi `[(1, 2), (2, 2)]` | Đúng như kết quả mong đợi | Pass |
