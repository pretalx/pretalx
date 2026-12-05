# U030 · `TableExportForm._get_columns` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 139–161)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U030_TableExportForm__get_columns.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| data['columns'] (bound) | P1: có key, danh sách >=1 tên hợp lệ; P2: có key nhưng rỗng | - | số phần tử: 0, 1, nom=3 |
| instance.pk / instance.columns | P1: pk có, columns list; P2: pk có, columns None/[] | - | không có biên số – chỉ phân hoạch |
| live_table | P1: True (lấy cột visible) | - | không có biên số – chỉ phân hoạch |
| preferences (user) | P1: user có pk + prefs có key tables.<name>.columns; P2: prefs không có key | P3: user None/user.pk None -> preferences None | không có biên số – chỉ phân hoạch |
| tên cột trong danh sách | P1: cột hợp lệ được offer | P2: cột trong exempt_columns (pk, actions); P3: cột exclude_from_export; P4: 'code'; P5: tên không tồn tại | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U030-BB-01 | data['columns']: P1; tên cột trong danh sách: P1 | form bound, table SubmissionTable có cột title,state,track | data.getlist('columns')=['state','title'] | trả về ['state','title'] (giữ thứ tự gửi lên) | Đúng như kết quả mong đợi | Pass |
| U030-BB-02 | data['columns']: P2 | bound, data=QueryDict('columns=') | columns=[''] | trả [] (list [''] khác rỗng nên không fallback; '' bị lọc) [NGHI LỖI: không fallback về cột mặc định khi chỉ gửi giá trị rỗng] | Đúng như kết quả mong đợi | Pass |
| U030-BB-03 | instance.pk / instance.columns: P1 | unbound, instance.pk=5, instance.columns=['track','title'] | form._get_columns() (gọi qua __init__) | ['track','title'] | Đúng như kết quả mong đợi | Pass |
| U030-BB-04 | instance.pk / instance.columns: P2 | unbound, instance.pk=5, instance.columns=None | form._get_columns() (gọi qua __init__) | bằng table.default_export_columns (lọc offered) | Đúng như kết quả mong đợi | Pass |
| U030-BB-05 | live_table: P1; tên cột trong danh sách: P2 | unbound, instance mới, table live với cột visible title,state,actions | form._get_columns() (gọi qua __init__) | ['title','state'] ('actions' bị loại vì exempt) | Đúng như kết quả mong đợi | Pass |
| U030-BB-06 | preferences: P1 | unbound, instance mới, table=None, user có prefs tables.SubmissionTable.columns=['state'] | form._get_columns() (gọi qua __init__) | ['state'] | Đúng như kết quả mong đợi | Pass |
| U030-BB-07 | preferences: P2 | unbound, instance mới, table=None, user có pk nhưng preferences không có key tables.SubmissionTable.columns | form._get_columns() (gọi qua __init__) | columns=[] -> fallback table.default_export_columns (đã lọc offered) | Đúng như kết quả mong đợi | Pass |
| U030-BB-08 | preferences: P3 | unbound, instance mới, table=None, user=None | form._get_columns() (gọi qua __init__) | default_export_columns lọc offered | Đúng như kết quả mong đợi | Pass |
| U030-BB-09 | tên cột trong danh sách: P3 | bound, SubmissionTable có cột title và cột C có exclude_from_export=True | data.getlist('columns')=['C','title'] | ['title'] (cột exclude_from_export bị loại) | Đúng như kết quả mong đợi | Pass |
| U030-BB-10 | tên cột trong danh sách: P4 | bound, SubmissionTable có cột code, title | data.getlist('columns')=['code','title'] | ['title'] ('code' bị loại) | Đúng như kết quả mong đợi | Pass |
| U030-BB-11 | tên cột trong danh sách: P5 | bound, SubmissionTable có cột title | data.getlist('columns')=['not_exist','title'] | ['title'] (tên không tồn tại bị loại) | Đúng như kết quả mong đợi | Pass |
