# U230 · `TablePreferencesForm._is_configurable` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/tables.py` (dòng 92–99)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U230_TablePreferencesForm__is_configurable.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| name | P1: thường; P2: 'code' | P3: thuộc exempt_columns (pk, actions) | không có biên số – chỉ phân hoạch |
| self.export | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| Input [self, name, column] → inner.exclude_from_export | P1: False/không có; P2: True | - | không có biên số – chỉ phân hoạch |
| Input [self, name, column] → inner.export_only | P1: False/không có; P2: True | - | không có biên số – chỉ phân hoạch |
| column có thuộc tính .column | P1: BoundColumn (có .column); P2: Column trần | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U230-BB-01 | name: P1; self.export: P1; inner.exclude_from_export: P1; column có thuộc tính .column: P1 | export=True | name='title', column là BoundColumn | True | Đúng như kết quả mong đợi | Pass |
| U230-BB-02 | name: P1; self.export: P1; inner.exclude_from_export: P2 | export=True | cột exclude_from_export=True | False | Đúng như kết quả mong đợi | Pass |
| U230-BB-03 | name: P2; self.export: P1 | export=True | name='code' | False | Đúng như kết quả mong đợi | Pass |
| U230-BB-04 | name: P1; self.export: P2; inner.export_only: P2 | export=False | cột export_only=True | False | Đúng như kết quả mong đợi | Pass |
| U230-BB-05 | name: P2; self.export: P2; inner.export_only: P1; column có thuộc tính .column: P2 | export=False | name='code', column là Column trần (không có .column), export_only=False | True | Đúng như kết quả mong đợi | Pass |
| U230-BB-06 | name: P3 | form.table.exempt_columns=('pk','actions') | name='pk' | False | Đúng như kết quả mong đợi | Pass |
