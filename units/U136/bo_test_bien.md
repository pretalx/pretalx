# U136 · `QuestionColumnMixin._load_all_answers` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 77–105)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U136_QuestionColumnMixin__load_all_answers.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U136-BB-05 | Biên | số dòng: P1 – 0 dòng | SubmissionTable dữ liệu rỗng, questions=[q1] | gọi _load_all_answers() | _answers_cache == {} và không truy vấn Answer | Đúng như kết quả mong đợi | Pass |
| U136-BB-06 | Cận biên | dòng: 1, answer:P1 | 1 submission s1, q1 có answer a1, cột question_q1 visible | table._load_all_answers() | _answers_cache == {s1.pk: {q1.id: a1}} | Đúng như kết quả mong đợi | Pass |
