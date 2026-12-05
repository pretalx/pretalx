# U003 · `SubmissionOrgaForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 320–417)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U003_SubmissionOrgaForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U003-BB-08 | Biên | content_locales: 1 (P1) | content_locales=['en'] | Form(event) | Không có 'content_locale' | Đúng như kết quả mong đợi | Pass |
| U003-BB-09 | Biên | submission_types: 1 (P1) | 1 type, duration không required | Form(event) | help_text duration không thêm duration_help | Đúng như kết quả mong đợi | Pass |
| U003-BB-10 | Cận biên | content_locales: 2 (P2) | ['en','de'] | Form(event) | content_locale.choices = named_content_locales | Đúng như kết quả mong đợi | Pass |
| U003-BB-11 | Cận biên | submission_types: 2 (P2) | 2 type, duration không required | Form(event) | help_text duration có thêm duration_help | Đúng như kết quả mong đợi | Pass |
