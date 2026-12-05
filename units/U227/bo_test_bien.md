# U227 · `InfoStep.get_form_initial` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 65–75)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U227_InfoStep_get_form_initial.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U227-BB-07 | Biên | GET submission_type/track: P5 (biên pk=0) | không có SubmissionType pk=0 | GET ?submission_type=0 | Không tìm thấy → không có khóa submission_type | Đúng như kết quả mong đợi | Pass |
| U227-BB-08 | Cận biên | GET submission_type/track: P2 (cận biên pk=1) | SubmissionType pk=1 thuộc event | GET ?submission_type=1 | result['submission_type'] == SubmissionType(pk=1) | Đúng như kết quả mong đợi | Pass |
