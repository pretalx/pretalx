# U370 · `QuestionView.target_tables` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 250–251)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U370_QuestionView_target_tables.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U370-BB-03 | Biên | số câu hỏi speaker: 1 | event có đúng 1 câu hỏi speaker Q2 | view.target_tables | target_tables['speakers'] có 1 dòng (Q2) | Đúng như kết quả mong đợi | Pass |
| U370-BB-04 | Cận biên | số câu hỏi speaker: 0 | event chỉ có 1 câu hỏi submission, không có câu hỏi speaker | view.target_tables | target_tables['speakers'] có 0 dòng; vẫn có khóa; 'sessions' có 1 dòng | Đúng như kết quả mong đợi | Pass |
