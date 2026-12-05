# U138 · `PretalxTable.as_values` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 249–258)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U138_PretalxTable_as_values.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U138-BB-03 | Biên | số dòng: P1 – 0 dòng | bảng rỗng, export_columns [title, state] | list(table.as_values()) | [['ID', 'Title', 'State']] (chỉ header) | Đúng như kết quả mong đợi | Pass |
| U138-BB-04 | Cận biên | dòng: 1, code:P1 | 1 submission code='ABC', title='T' | list(as_values()) | [[header], ['ABC', 'T', <state>]] | Đúng như kết quả mong đợi | Pass |
