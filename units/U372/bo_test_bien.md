# U372 · `EventReviewSettings.scores_formset` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/event.py` (dòng 423–439)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U372_EventReviewSettings_scores_formset.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U372-BB-03 | Biên | số category: 0 | event không có category | GET trang review settings | len(formset.forms)==0 | Đúng như kết quả mong đợi | Pass |
| U372-BB-04 | Cận biên | số category: 1 | event có 1 category | GET trang review settings | len(formset.forms)==1 | Đúng như kết quả mong đợi | Pass |
