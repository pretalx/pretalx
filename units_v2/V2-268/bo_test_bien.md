# V2-268 · `form_field_choices` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 33–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_268_form_field_choices.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-268-BB-06 | Biên | `len(field.choices) = 0` (biên dưới) | Không | `form_field_choices(forms.ChoiceField(choices=[]))` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-268-BB-07 | Cận biên | `len(field.choices) = 1` (cận biên dưới) | Không | `form_field_choices(forms.ChoiceField(choices=[("k", "Val")]))` | `{"k": "Val"}` | Đúng như kết quả mong đợi | Pass |
