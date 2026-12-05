# U374 · `TableExportView.table_picker_form` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 91–94)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U374_TableExportView_table_picker_form.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.export_table_class | P1: có class -> None; P2: None -> TablePickerForm | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U374-BB-01 | self.export_table_class: P1 | view.export_table_class=SubmissionTable | view.table_picker_form | None | Đúng như kết quả mong đợi | Pass |
| U374-BB-02 | self.export_table_class: P2 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions'),('SpeakerTable','Speakers')] | view.table_picker_form | Instance TablePickerForm với choices == export_table_choices (2 mục) | Đúng như kết quả mong đợi | Pass |
