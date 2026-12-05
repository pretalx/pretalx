# U119 · `form_errors` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/form_errors.py` (dòng 28–52)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U119_form_errors.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U119-BB-04 | Biên | forms (sau _flatten): P1 / số form 0 | - | form_errors() | Trả về {'errors': [], 'field_errors': []} | Đúng như kết quả mong đợi | Pass |
| U119-BB-05 | Cận biên | forms (sau _flatten): P2 / số form 1; form.error_summary_rendered: P1; fields: P1 | Form có non_field_error 'Bad', hidden field lỗi 'H', visible field 'title' lỗi | form_errors(form) | errors==['Bad','H']; field_errors==[BoundField title]; form.error_summary_rendered=True | Đúng như kết quả mong đợi | Pass |
| U119-BB-06 | Cận biên | forms (sau _flatten): số form 2 (+ None) | form A lỗi 'a', form B lỗi 'b' | form_errors(A, None, B) | errors==['a','b'] (None bị bỏ) | Đúng như kết quả mong đợi | Pass |
