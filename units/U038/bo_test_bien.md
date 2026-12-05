# U038 · `Submission.editable` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 353–393)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U038_Submission_editable.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U038-BB-16 | Biên | deadline: =now (P2) | mock now=T; cfp.deadline=T; draft không code | editable | True | Đúng như kết quả mong đợi | Pass |
| U038-BB-17 | Cận biên | deadline: now-1s (P3) | cfp.deadline=T-1s; draft không code | editable | False | Đúng như kết quả mong đợi | Pass |
| U038-BB-18 | Cận biên | deadline: now+1s (P2) | cfp.deadline=T+1s | editable | True | Đúng như kết quả mong đợi | Pass |
