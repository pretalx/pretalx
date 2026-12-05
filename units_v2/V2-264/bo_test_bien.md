# V2-264 · `QuestionColumnMixin.get_questions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 35–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_264_QuestionColumnMixin_get_questions.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-264-BB-05 | Biên | `user.pk = 0` (biên dưới falsy) | Lớp con có `question_target = "submission"` | `get_questions(event, User(pk=0))` | `[]` (không gọi `questions_for_user`) | Đúng như kết quả mong đợi | Pass |
| V2-264-BB-06 | Cận biên | `user.pk = 1` (cận biên dưới truthy) | Lớp con có `question_target = "submission"`, `questions_for_user` stubbed | `get_questions(event, User(pk=1))` | Gọi `questions_for_user(event, user).filter(target="submission")` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
