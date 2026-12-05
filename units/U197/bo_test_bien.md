# U197 · `SubmissionOrgaForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 474–499)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U197_SubmissionOrgaForm_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U197-BB-07 | Biên | end: =start (P2) | - | start=end=10:00:00, room=R1 | Không lỗi (chỉ start > end mới lỗi) | Đúng như kết quả mong đợi | Pass |
| U197-BB-08 | Cận biên | end: start-1s (P3) | - | start=10:00:00, end=09:59:59, room=R1 | Lỗi trên 'end': 'The end time has to be after the start time.' | Đúng như kết quả mong đợi | Pass |
| U197-BB-09 | Cận biên | end: start+1s (P2) | - | start=10:00:00, end=10:00:01, room=R1 | Không lỗi | Đúng như kết quả mong đợi | Pass |
