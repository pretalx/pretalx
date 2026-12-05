# U110 · `QuestionOrgaForm.clean_options` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 463–482)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U110_QuestionOrgaForm_clean_options.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U110-BB-09 | Biên | dòng văn bản: 0 dòng không rỗng | - | file '\n  \n' | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U110-BB-10 | Cận biên | dòng văn bản: 1 dòng không rỗng (P1) | - | file 'Only' | Trả về ['Only'] | Đúng như kết quả mong đợi | Pass |
