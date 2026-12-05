# U169 · `QuestionView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 383–413)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U169_QuestionView_get_context_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U169-BB-05 | Biên | số câu trả lời: 0 | câu hỏi chưa có trả lời; action detail | GET chi tiết | context['grouped_answers_json']=='[]' | Đúng như kết quả mong đợi | Pass |
| U169-BB-06 | Cận biên | số câu trả lời: 1 | câu hỏi có 1 câu trả lời; action detail | GET chi tiết | json.loads(context['grouped_answers_json']) là list 1 phần tử | Đúng như kết quả mong đợi | Pass |
