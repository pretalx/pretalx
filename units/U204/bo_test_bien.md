# U204 · `I18nLabelMixin.id_for_label` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 230–241)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U204_I18nLabelMixin_id_for_label.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U204-BB-04 | Biên | first=0 | locales=['en','de'], enabled=['en','de'] | id_='id_name' | 'id_name_0' | Đúng như kết quả mong đợi | Pass |
| U204-BB-05 | Biên | first=len-1 | locales=['en','de','fr'], enabled=['fr'] | id_='id_name' | 'id_name_2' | Đúng như kết quả mong đợi | Pass |
| U204-BB-06 | Cận biên | first=1 | locales=['en','de','fr'], enabled=['de'] | id_='id_name' | 'id_name_1' | Đúng như kết quả mong đợi | Pass |
