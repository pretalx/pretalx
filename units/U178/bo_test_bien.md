# U178 · `InfoForm.clean_additional_speaker` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 284–308)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U178_InfoForm_clean_additional_speaker.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U178-BB-06 | Biên | tổng: =max (P1) | max_speakers=3, submission mới | emails=['a@x','b@x'] | 1+0+2=3 -> hợp lệ; trả về emails | Đúng như kết quả mong đợi | Pass |
| U178-BB-07 | Cận biên | tổng: max+1 (P2) | max_speakers=3 | emails=['a@x','b@x','c@x'] | ValidationError 'This would exceed the maximum of 3 speakers per proposal. Currently: 1 speaker(s) and 0 pending invitation(s).' | Đúng như kết quả mong đợi | Pass |
| U178-BB-08 | Cận biên | tổng: max-1 (P1) | max_speakers=3 | emails=['a@x'] | Hợp lệ | Đúng như kết quả mong đợi | Pass |
