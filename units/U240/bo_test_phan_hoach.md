# U240 · `build_session_mail_task_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/compose.py` (dòng 37–51)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U240_build_session_mail_task_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| recipient_contexts | P1: rỗng; P2: ctx chỉ có speaker; P3: ctx có speaker+submission; P4: có speaker+submission+slot | P5: ctx thiếu 'speaker' → KeyError | số phần tử: 0, 1, 2 |
| submission / slot | P1: None/falsy (bỏ qua); P2: đối tượng có pk | - | không có biên số – chỉ phân hoạch |
| skip_queue | P1: False (mặc định); P2: True | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U240-BB-01 | recipient_contexts: P1; skip_queue: P1 | template pk=1 | template, recipient_contexts=[] | {'template_id':1,'recipients':[],'skip_queue':False} | Đúng như kết quả mong đợi | Pass |
| U240-BB-02 | recipient_contexts: P2; submission / slot: P1; skip_queue: P2 | template pk=1; speaker pk=10 | recipient_contexts=[{'speaker':s10,'submission':None,'slot':None}], skip_queue=True | {'template_id':1,'recipients':[{'speaker_id':10}],'skip_queue':True} (không có khoá submission_id/slot_id) | Đúng như kết quả mong đợi | Pass |
| U240-BB-03 | recipient_contexts: P3; submission / slot: P2; skip_queue: P1 | speaker 10; submission pk=20 | [{'speaker':s10,'submission':sub20}] | recipients==[{'speaker_id':10,'submission_id':20}]; skip_queue==False | Đúng như kết quả mong đợi | Pass |
| U240-BB-04 | recipient_contexts: P4; submission / slot: P2; skip_queue: P1 | speaker 11; submission pk=20; slot pk=30 | [{'speaker':s11,'submission':sub20,'slot':slot30}] | recipients==[{'speaker_id':11,'submission_id':20,'slot_id':30}] | Đúng như kết quả mong đợi | Pass |
| U240-BB-05 | recipient_contexts: P5; skip_queue: P1 | - | [{'submission':sub20}] | KeyError 'speaker' | Đúng như kết quả mong đợi | Pass |
