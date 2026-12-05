# V2-096 · `send_state_mail` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 383–404)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_096_send_state_mail.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-096-BB-06 | Biên | `len(submission.sorted_speakers) == 0` (vòng lặp 0 lần) | `state=ACCEPTED`, `sorted_speakers=[]` | `send_state_mail(submission)` | Gọi `mail_template_by_role`, 0 lần gọi `render_template_to_mail` và `save_draft` | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-07 | Cận biên | `len(submission.sorted_speakers) == 1` (`0 + 1`, vòng lặp 1 lần) | `state=ACCEPTED`, `sorted_speakers=[spk1(user_id=1)]` | `send_state_mail(submission)` | Gọi `render_template_to_mail` và `save_draft` đúng 1 lần cho `spk1` | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-08 | Cận biên | `len(submission.sorted_speakers) == 2` (`1 + 1`, vòng lặp 2 lần) | `state=ACCEPTED`, `sorted_speakers=[spk1(user_id=1), spk2(user_id=2)]` | `send_state_mail(submission)` | Gọi `render_template_to_mail` và `save_draft` đúng 2 lần cho `spk1`, `spk2` | Đúng như kết quả mong đợi | Pass |
