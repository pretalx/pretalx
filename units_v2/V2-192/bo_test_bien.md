# V2-192 · `question_answer_summary` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 211–241)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_192_question_answer_summary.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-192-BB-06 | Biên | `len(answers) == 0` (min, nhánh `FILE`) | `question.variant = QuestionVariant.FILE`, `answers = []` | `question_answer_summary(question=q, talks=t, speakers=s)` | `answer_count == 0`, `grouped_answers == []` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-07 | Cận biên | `len(answers) == 1` (min+1, nhánh `FILE`) | `question.variant = QuestionVariant.FILE`, `answers = [a1]` | `question_answer_summary(question=q, talks=t, speakers=s)` | `answer_count == 1`, `grouped_answers == [{"answer": a1, "count": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-08 | Cận biên | `len(answers) == 2` (vòng lặp > 1 phần tử, nhánh `FILE`) | `question.variant = QuestionVariant.FILE`, `answers = [a1, a2]` | `question_answer_summary(question=q, talks=t, speakers=s)` | `answer_count == 2`, `grouped_answers == [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}]` | Đúng như kết quả mong đợi | Pass |
