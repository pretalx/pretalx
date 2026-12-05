# U011 · `TableExportForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 27–105)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U011_TableExportForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U011-BB-08 | Biên | len(event.locales): min=1 | event.locales=['en'] | unbound | không có field 'csv_locale'/'json_locale'/'xlsx_locale'; option_field_names = [('xlsx','xlsx_list_delimiter'),('csv','csv_delimiter'),('csv','csv_list_delimiter')] | Đúng như kết quả mong đợi | Pass |
| U011-BB-09 | Cận biên | len(event.locales): min+1=2 | event.locales=['en','de'] | unbound | có thêm 'xlsx_locale','json_locale','csv_locale'; json_locale.initial='__all__'; csv_locale.initial=event.locale | Đúng như kết quả mong đợi | Pass |
