# U240 · `build_session_mail_task_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/compose.py` (dòng 37–51)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U240_build_session_mail_task_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U240-BB-06 | Biên | recipient_contexts: 0 | template pk=1 | template, recipient_contexts=[] | {'template_id':1,'recipients':[],'skip_queue':False} | Đúng như kết quả mong đợi | Pass |
| U240-BB-07 | Biên | 1 phần tử: P2 | speaker pk=10 | [{'speaker':s10}] | recipients==[{'speaker_id':10}] | Đúng như kết quả mong đợi | Pass |
| U240-BB-08 | Cận biên | 2 phần tử: P3, P4 | speaker 10, 11; submission pk=20; slot pk=30 | [{'speaker':s10,'submission':sub20},{'speaker':s11,'submission':sub20,'slot':slot30}], skip_queue=True | recipients==[{'speaker_id':10,'submission_id':20},{'speaker_id':11,'submission_id':20,'slot_id':30}]; skip_queue==True | Đúng như kết quả mong đợi | Pass |
