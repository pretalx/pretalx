# V2-161 · `PretalxTable.configuration_form` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 374–383)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_161_PretalxTable_configuration_form.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-161-BB-06 | Biên | `len(available_columns) = 0` (ngưỡng `> 0` sai) | `configurable=True`, `default_columns=[]`, `available_columns=[]` | `PretalxTable.configuration_form.func(self)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-161-BB-07 | Cận biên | `len(available_columns) = 1` (`0 + 1`, ngưỡng `> 0` đúng) | `configurable=True`, `default_columns=[]`, `available_columns=['col1']` | `PretalxTable.configuration_form.func(self)` | Trả về `TablePreferencesForm(table=self)` | Đúng như kết quả mong đợi | Pass |
