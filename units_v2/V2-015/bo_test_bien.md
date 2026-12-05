# V2-015 · `AnswerCreateSerializer.validate` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 355–388)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_015_AnswerCreateSerializer_validate.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-015-BB-08 | Cận biên | `len(options) = 0` (min-1, không hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION) | `data={"question": q, "options": [], "submission": sub}` | `ValidationError({"options": "This field is required for choice or multiple-choice question."})` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-09 | Biên | `len(options) = 1` (min, hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION); Option(pk=10, question_id=1) | `data={"question": q, "options": [opt1], "submission": sub}` | Trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-10 | Cận biên | `len(options) = 2` (min+1, hợp lệ) | Question(pk=1, variant=MULTIPLE, target=SUBMISSION); Option(pk=10, question_id=1), Option(pk=11, question_id=1) | `data={"question": q, "options": [opt1, opt2], "submission": sub}` | Trả về `data` | Đúng như kết quả mong đợi | Pass |
