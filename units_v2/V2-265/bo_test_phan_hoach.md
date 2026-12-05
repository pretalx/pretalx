# U138 · `PretalxTable.as_values` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 249–258)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U138_PretalxTable_as_values.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| exclude_columns | P1: None; P2: tập tên cột | - | không có biên số – chỉ phân hoạch |
| Input [self, exclude_columns] → record.code | P1: có; P2: None/'' -> dùng pk | - | không có biên số – chỉ phân hoạch |
| số dòng | P1: 0; P2: >=1 | - | 0, 1, nom=3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U138-BB-01 | exclude_columns: P1; record.code: P1; số dòng: P2 | 3 submission có code 'A1','A2','A3'; export_columns [title, state] | list(table.as_values()) | 4 phần tử: header ['ID','Title','State'] + 3 dòng theo thứ tự rows, cột đầu là code | Đúng như kết quả mong đợi | Pass |
| U138-BB-02 | exclude_columns: P2; record.code: P2 | 1 record không có code, pk=9, title='T'; export_columns [title, state] | list(table.as_values(exclude_columns=['state'])) | [['ID','Title'], [9, 'T']] | Đúng như kết quả mong đợi | Pass |
