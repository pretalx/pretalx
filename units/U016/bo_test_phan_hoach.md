# U016 · `TablePreferencesForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/tables.py` (dòng 25–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U016_TablePreferencesForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| table | P1: đối tượng bảng | P2: None/falsy | không có biên số – chỉ phân hoạch |
| export | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| selected | P1: None (dùng column.visible); P2: list tên | - | không có biên số – chỉ phân hoạch |
| ordering | P1: None (dùng table.current_ordering); P2: list có cột orderable | P3: chứa cột không orderable/không cấu hình được | số mức: 0, 1, 4, 5, 6 |
| cột cấu hình được nhưng không có trong canonical_column_names | - | P1: có (KeyError) | không có biên số – chỉ phân hoạch |
| default_columns của table | P1: table.default_columns; P2: None -> Meta.fields; P3: cả hai None -> shown_columns | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U016-BB-01 | table: P1; export: P1; selected: P1; ordering: P1; default_columns của table: P1 | bảng có cột title (visible, orderable), state (ẩn, orderable), pk, actions; table.order_by=('-title',); table.default_columns=['title','zzz'] | TablePreferencesForm(table=t) (export=False, selected=None, ordering=None) | shown_columns=[title], hidden_columns=[state]; pk/actions không xuất hiện; sort_levels=[{'column':'title','direction':'desc','numeric':False}]; default_columns=['title'] | Đúng như kết quả mong đợi | Pass |
| U016-BB-02 | selected: P2; ordering: P2; default_columns của table: P3 | như trên nhưng table.default_columns=None và không có Meta.fields | selected=['state','title'], ordering=['state'] | shown_columns theo thứ tự ['state','title']; hidden_columns=[]; sort_levels=[{'column':'state','direction':'asc','numeric':False}]; default_columns=['state','title'] | Đúng như kết quả mong đợi | Pass |
| U016-BB-03 | export: P2; default_columns của table: P2 | bảng có cột title, 'code' và cột C exclude_from_export=True; default_columns=None; Meta.fields=('title','code') | export=True, selected=[] | 'code' và C không xuất hiện ở shown/hidden; default_columns=['title'] (lấy từ Meta.fields, lọc theo cột đã biết) | Đúng như kết quả mong đợi | Pass |
| U016-BB-04 | table: P2 | - | table=None | ValueError('No table provided to TablePreferencesForm') | Đúng như kết quả mong đợi | Pass |
| U016-BB-05 | ordering: P3 | bảng có cột title orderable | ordering=['unknown','title'] | sort_levels chỉ có title | Đúng như kết quả mong đợi | Pass |
| U016-BB-06 | cột cấu hình được nhưng không có trong canonical_column_names: P1 | table.columns có cột 'x' cấu hình được nhưng canonical_column_names không chứa 'x' (extra_columns) | TablePreferencesForm(table=t) | kỳ vọng bỏ qua/xếp cuối; thực tế KeyError 'x' [NGHI LỖI] | XFAIL (NGHI LỖI: KeyError khi cột không có trong canonical_column_names) | XFAIL |
