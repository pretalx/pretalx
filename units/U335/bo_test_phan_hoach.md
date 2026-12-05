# U335 · `render_export` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 414–421)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U335_render_export.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| config['serializer'] | P1: 'csv'/'json'/'xlsx' hoặc serializer plugin | P2: không tồn tại/None | không có biên số – chỉ phân hoạch |
| config['serializer_options'] | P1: None; P2: dict | - | không có biên số – chỉ phân hoạch |
| build_export_table | P1: thành công | P2: raise ExportError ('unknown table'/'permission denied') | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U335-BB-01 | config['serializer']: P1; config['serializer_options']: P1; build_export_table: P1 | user orga có quyền export SubmissionTable, event.tz=Europe/Berlin | config={'serializer':'csv','table':'SubmissionTable','columns':['title']} | file chứa CSV với header 'ID,Title'; datetime xuất theo tz Europe/Berlin | Đúng như kết quả mong đợi | Pass |
| U335-BB-02 | config['serializer']: P1; config['serializer_options']: P2; build_export_table: P1 | như trên | serializer_options={'delimiter':';'} | CSV dùng dấu ';' | Đúng như kết quả mong đợi | Pass |
| U335-BB-03 | config['serializer']: P2 | event bất kỳ | config={'serializer':'pdf'} | ExportError('unknown format'); file không bị ghi | Đúng như kết quả mong đợi | Pass |
| U335-BB-04 | build_export_table: P2 | config['table']='Unknown' | serializer='csv' | ExportError('unknown table') | Đúng như kết quả mong đợi | Pass |
| U335-BB-05 | build_export_table: P2 | user không có export_permission | serializer='csv', table hợp lệ | ExportError('permission denied') | Đúng như kết quả mong đợi | Pass |
