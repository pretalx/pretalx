# V2-327 · `CfPQuestionRemind.form_valid` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 594–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_327_CfPQuestionRemind_form_valid.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-327-BB-05 | Biên | `len(people) = 0` (vòng lặp 0 lần) | `people = []` | `view.form_valid(form)` | `save_draft` gọi 0 lần, trả về `super().form_valid(form)` | Đúng như kết quả mong đợi | Pass |
| V2-327-BB-06 | Cận biên | `len(people) = 1` (vòng lặp 1 lần) | `people = [p1]` đều thiếu 1 câu hỏi | `view.form_valid(form)` | `save_draft` gọi đúng 1 lần cho `[p1]` | Đúng như kết quả mong đợi | Pass |
| V2-327-BB-07 | Cận biên | `len(people) = 2` (vòng lặp 2 lần) | `people = [p1, p2]` đều thiếu câu hỏi | `view.form_valid(form)` | `save_draft` gọi đúng 2 lần (lần lượt `[p1]` và `[p2]`) | Đúng như kết quả mong đợi | Pass |
