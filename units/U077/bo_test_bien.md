# U077 · `save_draft` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 25–59)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U077_save_draft.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U077-BB-04 | Biên | speaker hợp lệ: 1 | s1.effective_email='s1@x.org' | save_draft(mail, to_speakers=[s1], submissions=[sub]) | Trả mail; mail.to_speakers=={s1}; mail.submissions=={sub} | Đúng như kết quả mong đợi | Pass |
| U077-BB-05 | Biên | speaker hợp lệ: 0 (P3) | s2.effective_email=''; mail.to='' | save_draft(mail, to_speakers=[s2]) | None; s2.log_action('pretalx.mail.skipped', orga=True, data={'subject': ...}) được gọi; logger.warning 'Dropping mail recipient ...' | Đúng như kết quả mong đợi | Pass |
| U077-BB-06 | Cận biên | speaker hợp lệ: 2 trong 3 | s1, s3 có email; s2 không | save_draft(mail, to_speakers=(s for s in [s1,s2,s3])) | Trả mail; to_speakers=={s1,s3}; s2 bị log skipped | Đúng như kết quả mong đợi | Pass |
