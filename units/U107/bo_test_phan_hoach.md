# U107 · `PreferencesView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/person.py` (dòng 185–235)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U107_PreferencesView_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.body | B1: JSON object hợp lệ | B2: không phải JSON ('abc'); B3: JSON hợp lệ nhưng không phải object (vd '[1]') | không có biên số – chỉ phân hoạch |
| data['table_name'] | N1: chuỗi khác rỗng (vd 'submissions') | N2: thiếu/None; N3: chuỗi rỗng '' | không có biên số – chỉ phân hoạch |
| data['reset'] | S1: truthy (true); S2: falsy/thiếu (mặc định False) | - | không có biên số – chỉ phân hoạch |
| data['columns'] | C1: None/thiếu (bỏ qua); C2: list (len>=0) | C3: không phải list (str, dict, số) | số phần tử: 0, 1, 2 (min=0) |
| data['ordering'] | D1: None/thiếu; D2: list rỗng → clear; D3: list khác rỗng → set | D4: không phải list | số phần tử: 0 (clear), 1 (set), 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U107-BB-01 | request.body: B1; table_name: N1; reset: S1 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView; preferences đã có tables.submissions.columns và ordering | body={'table_name':'submissions','reset':true} | 200 {'success': true}; khoá tables.submissions.columns và tables.submissions.ordering bị xoá và lưu DB | Đúng như kết quả mong đợi | Pass |
| U107-BB-02 | request.body: B1; table_name: N1; reset: S2; columns: C2; ordering: D3 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={'table_name':'submissions','columns':['title','state'],'ordering':['-title']} | 200 {'success': true}; preferences.tables.submissions.columns=['title','state'], ordering=['-title'] được lưu | Đúng như kết quả mong đợi | Pass |
| U107-BB-03 | request.body: B1; table_name: N1; reset: S2; columns: C1; ordering: D2 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView; preferences đã có tables.submissions.columns=['title'] và ordering=['-title'] | body={'table_name':'submissions','ordering':[]} | 200 {'success': true}; khoá tables.submissions.ordering bị xoá; tables.submissions.columns giữ nguyên ['title'] | Đúng như kết quả mong đợi | Pass |
| U107-BB-04 | request.body: B1; table_name: N1; reset: S2; columns: C2; ordering: D1 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView; preferences đã có ordering=['-title'] | body={'table_name':'submissions','columns':['state']} | 200 {'success': true}; columns=['state'] được lưu; ordering giữ nguyên ['-title'] | Đúng như kết quả mong đợi | Pass |
| U107-BB-05 | request.body: B2 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body='abc' | 400, JSON {'error': 'Invalid JSON'}; preferences không đổi | Đúng như kết quả mong đợi | Pass |
| U107-BB-06 | request.body: B3 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body='[1]' | Mong đợi 400 dữ liệu không hợp lệ. Thực tế data.get → AttributeError bị bắt → 500 {'error': "'list' object has no attribute 'get'"} [NGHI LỖI: thiếu kiểm tra kiểu object → trả 500 thay vì 400] | XFAIL (NGHI LỖI: thiếu kiểm tra kiểu object -> trả 500 thay vì 400) | XFAIL |
| U107-BB-07 | table_name: N2 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={} | 400, {'error': 'table_name is required'} | Đúng như kết quả mong đợi | Pass |
| U107-BB-08 | table_name: N3 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={'table_name': ''} | 400, {'error': 'table_name is required'} | Đúng như kết quả mong đợi | Pass |
| U107-BB-09 | columns: C3 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={'table_name':'submissions','columns':'title'} | 400 {'error': 'columns must be a list'}; không lưu | Đúng như kết quả mong đợi | Pass |
| U107-BB-10 | ordering: D4 | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={'table_name':'submissions','columns':['title'],'ordering':{'a':1}} | 400 {'error': 'ordering must be a list'}; không lưu (kể cả columns hợp lệ đi kèm) | Đúng như kết quả mong đợi | Pass |
