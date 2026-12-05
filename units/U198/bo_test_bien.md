# U198 · `Submission.active_resources` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 636–643)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U198_Submission_active_resources.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U198-BB-05 | Biên | số resource: 0 (P1) | submission không resource | active_resources | [] | Đúng như kết quả mong đợi | Pass |
| U198-BB-06 | Cận biên | số resource: 3 (P3) | R1 link='https://b.org', R4 link='https://a.org', R2 file (link '') | active_resources | [R2, R4, R1] (link rỗng '' đứng đầu, rồi theo thứ tự chữ) | Đúng như kết quả mong đợi | Pass |
