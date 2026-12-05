# U233 · `PretalxTable.export_columns` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 241–247)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U233_PretalxTable_export_columns.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cột (visible) | P1: cột thường | P2: exclude_from_export=True; P3: tên 'pk','actions','code' | không có biên số – chỉ phân hoạch |
| cột ẩn | - | P1: column.visible=False (không duyệt) | không có biên số – chỉ phân hoạch |
| cache | P1: lần đầu; P2: sau khi _set_columns xoá cache | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U233-BB-01 | cột: P1; cache: P1 | bảng có cột visible title, state (cột thường) | table.export_columns (lần đầu) | [BoundColumn title, BoundColumn state] | Đúng như kết quả mong đợi | Pass |
| U233-BB-02 | cột: P2 | bảng visible: title và cột C exclude_from_export=True | table.export_columns | chỉ BoundColumn 'title' | Đúng như kết quả mong đợi | Pass |
| U233-BB-03 | cột: P3 | bảng visible: pk, code, title, actions | table.export_columns | chỉ BoundColumn 'title' | Đúng như kết quả mong đợi | Pass |
| U233-BB-04 | cột ẩn: P1 | cột 'state' bị hide | table.export_columns | 'state' không có trong kết quả | Đúng như kết quả mong đợi | Pass |
| U233-BB-05 | cache: P2 | gọi export_columns, rồi _set_columns(['state']) | table.export_columns | lần gọi sau phản ánh cột mới ['state'] | Đúng như kết quả mong đợi | Pass |
