# V2-082 · `MailTemplateForm.grouped_placeholders` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/template.py` (dòng 35–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_082_MailTemplateForm_grouped_placeholders.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-082-BB-06 | Biên | `len(placeholders)` = 0 (min, P1) | `get_valid_placeholders` trả về `{}` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-07 | Cận biên | `len(placeholders)` = 1 (min+1, P2) | 1 placeholder hiển thị (`required_context=["user"]`) | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"user": [p1]}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-08 | Cận biên | `len(placeholders)` = 2 (nhiều phần tử cùng nhóm) | 2 placeholder hiển thị cùng `required_context=["submission"]` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"submission": [p1, p2]}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-09 | Biên | `len(required_context)` = 0 (`[]`, rơi vào `other`) | 1 placeholder hiển thị với `required_context=[]` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"other": [p1]}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-10 | Cận biên | `len(required_context)` = 1 (`["slot"]`) | 1 placeholder hiển thị với `required_context=["slot"]` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {"slot": [p1]}` | Đúng như kết quả mong đợi | Pass |
