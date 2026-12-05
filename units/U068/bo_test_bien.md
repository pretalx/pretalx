# U068 · `Answer.answer_string` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/question.py` (dòng 533–556)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U068_Answer_answer_string.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U068-BB-14 | Biên | options: 0 (P1) | Q choices | không option | '' | Đúng như kết quả mong đợi | Pass |
| U068-BB-15 | Cận biên | options: 2 (P2) | Q multiple_choice | options A('Red'), B('Blue') | 'Red, Blue' | Đúng như kết quả mong đợi | Pass |
