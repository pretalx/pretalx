# V2-381 · `replace_question_options` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 30–39)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_381_replace_question_options.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-381-BB-04 | Biên | `len(options_data) = 0` (biên dưới vòng lặp) | `transaction.atomic` được stub | `options_data=[]` | Gọi `delete()` 1 lần, `create()` 0 lần | Đúng như kết quả mong đợi | Pass |
| V2-381-BB-05 | Cận biên | `len(options_data) = 1` (min + 1) | `transaction.atomic` được stub | `options_data=[{"answer": "A"}]` | Gọi `delete()` 1 lần, `create(answer="A")` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-381-BB-06 | Cận biên | `len(options_data) = 2` (min + 2) | `transaction.atomic` được stub | `options_data=[{"answer": "A"}, {"answer": "B"}]` | Gọi `delete()` 1 lần, `create` 2 lần theo đúng thứ tự `"A"`, `"B"` | Đúng như kết quả mong đợi | Pass |
