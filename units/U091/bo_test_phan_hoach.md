# U091 · `PretalxTable._set_columns` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 385–413)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U091_PretalxTable__set_columns.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| selected_columns | P1: tên hợp lệ; P2: rỗng | P3: tên không tồn tại; P4: cột export_only khi for_export=False | số phần tử: 0, 1, nom=2 |
| for_export | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| exempt_columns 'pk','actions' | P1: có trong bảng; P2: không có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U091-BB-01 | selected_columns: P1; for_export: P1; exempt_columns 'pk','actions': P1 | bảng cột pk,title,state,actions; for_export=False; đã gọi export_columns trước | _set_columns(['state','title']) | visible: pk,state,title,actions; sequence=['pk','state','title','actions']; 'export_columns' không còn trong table.__dict__ | Đúng như kết quả mong đợi | Pass |
| U091-BB-02 | for_export: P2 | for_export=True, cột abstract export_only | ['abstract'] | abstract visible; sequence bắt đầu 'pk','abstract' | Đúng như kết quả mong đợi | Pass |
| U091-BB-03 | exempt_columns 'pk','actions': P2 | bảng không có pk/actions | ['title'] | không lỗi; sequence=['title','state'] | Đúng như kết quả mong đợi | Pass |
| U091-BB-04 | selected_columns: P3 | bảng cột pk,title,state,actions | _set_columns(['state','zzz']) | 'zzz' bị bỏ qua; visible: pk,state,actions; sequence=['pk','state','title','actions'] | Đúng như kết quả mong đợi | Pass |
| U091-BB-05 | selected_columns: P4 | for_export=False; cột 'abstract' export_only=True | ['abstract','title'] | abstract bị ẩn | Đúng như kết quả mong đợi | Pass |
