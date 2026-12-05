# V2-307 · `MailTemplate.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/models/templates.py` (dòng 102–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_307_MailTemplate_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-307-BB-05 | Biên | `len(self.text) = 0` (`""`, P1) | `tmpl.text=""`, `tmpl.event_id=1` | `tmpl.clean()` | Bỏ qua `validate_text_no_empty_links`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-307-BB-06 | Cận biên | `len(self.text) = 1` (`"a"`, `0 + 1`, P2) | `tmpl.text="a"`, `tmpl.event_id=1` | `tmpl.clean()` | Gọi `validate_text_no_empty_links` đúng 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
