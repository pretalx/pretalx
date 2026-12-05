# U107 · `PreferencesView.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/person.py` (dòng 185–235)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U107_PreferencesView_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U107-BB-11 | Biên | ordering: D2 / len=0 (min) | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView; ordering cũ=['title'] | body={'table_name':'submissions','ordering':[]} | 200 success; khoá tables.submissions.ordering bị xoá | Đúng như kết quả mong đợi | Pass |
| U107-BB-12 | Biên | columns: C2 / len=0 (min) | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={'table_name':'submissions','columns':[]} | 200 success; columns được set thành [] (không bị xoá như ordering) | Đúng như kết quả mong đợi | Pass |
| U107-BB-13 | Cận biên | ordering: D3 / len=1 (min+1) | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={'table_name':'submissions','ordering':['title']} | 200 success; ordering=['title'] được lưu | Đúng như kết quả mong đợi | Pass |
| U107-BB-14 | Cận biên | columns: C2 / len=1 (min+1) | user orga có quyền event.orga_access_event, request.event=E, POST JSON tới PreferencesView | body={'table_name':'submissions','columns':['title']} | 200 success; columns=['title'] | Đúng như kết quả mong đợi | Pass |
