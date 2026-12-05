# U124 · `QuestionOrgaForm._get_pending_option_count` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 484–496)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U124_QuestionOrgaForm__get_pending_option_count.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U124-BB-08 | Biên | uploaded: len=0 (P2) | instance 3 options; formset=None | options=[] | Trả về 3 (current) | Đúng như kết quả mong đợi | Pass |
| U124-BB-09 | Biên | từng form: đếm = 0 (P3) | formset hợp lệ, mọi form DELETE | options=None | Trả về 0 | Đúng như kết quả mong đợi | Pass |
| U124-BB-10 | Cận biên | uploaded: len=1 (P1) | instance có 3 options | options=['a'], options_replace=False | Trả về 4 | Đúng như kết quả mong đợi | Pass |
