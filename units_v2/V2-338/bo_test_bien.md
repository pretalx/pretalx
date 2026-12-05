# U374 · `TableExportView.table_picker_form` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 91–94)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U374_TableExportView_table_picker_form.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U374-BB-03 | Biên | choices: 0 | export_table_class=None; export_table_choices=[] | view.table_picker_form | TablePickerForm với choices rỗng (không None) | Đúng như kết quả mong đợi | Pass |
| U374-BB-04 | Cận biên | choices: 1 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions')] | view.table_picker_form | TablePickerForm với 1 choice | Đúng như kết quả mong đợi | Pass |
