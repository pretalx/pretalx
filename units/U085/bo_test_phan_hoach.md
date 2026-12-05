# U085 · `widget_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/widget.py` (dòng 85–127)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U085_widget_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.method | P1: OPTIONS; P2: GET | - | không có biên số – chỉ phân hoạch |
| quyền schedule.view_widget_schedule | P1: có | P2: không → Http404 | không có biên số – chỉ phân hoạch |
| version (tham số hoặc ?v=) | P1: rỗng; P2: 'wip'; P3: version tồn tại; P4: version không tồn tại | - | không có biên số – chỉ phân hoạch |
| quyền schedule.orga_view_schedule (khi wip) | P1: có | P2: không → Http404 | không có biên số – chỉ phân hoạch |
| Input [request, event, version] → schedule cuối cùng | P1: có | P2: None → Http404 | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U085-BB-01 | request.method: P1 | - | OPTIONS /widget/schedule.json | JsonResponse {} 200 với header Access-Control-Allow-Origin='*', Access-Control-Allow-Headers='authorization,content-type' | Đúng như kết quả mong đợi | Pass |
| U085-BB-02 | request.method: P2; quyền schedule.view_widget_schedule: P1; version (tham số hoặc ?v=): P1; schedule cuối cùng: P1 | event public có current v1 | GET không v | 200 JSON = build_widget_data(current, all_talks=False); có header CORS '*' | Đúng như kết quả mong đợi | Pass |
| U085-BB-03 | request.method: P2; quyền schedule.view_widget_schedule: P1; version (tham số hoặc ?v=): P2; quyền schedule.orga_view_schedule (khi wip): P1; schedule cuối cùng: P1 | user là orga có quyền orga_view_schedule | GET ?v=wip | 200 JSON từ wip_schedule với all_talks=True (wip.version None) | Đúng như kết quả mong đợi | Pass |
| U085-BB-04 | request.method: P2; quyền schedule.view_widget_schedule: P1; version (tham số hoặc ?v=): P3; schedule cuối cùng: P1 | event có schedule v1, v2 (current) | GET ?v=V1 | 200 JSON dựng từ schedule v1 (khớp iexact) | Đúng như kết quả mong đợi | Pass |
| U085-BB-05 | request.method: P2; quyền schedule.view_widget_schedule: P1; version (tham số hoặc ?v=): P4; schedule cuối cùng: P1 | event có current v2 | GET ?v=zzz | Fallback current v2: JSON dựng từ v2 | Đúng như kết quả mong đợi | Pass |
| U085-BB-06 | request.method: P2; quyền schedule.view_widget_schedule: P2 | event không public / schedule ẩn, user anonymous | GET | Ném Http404 | Đúng như kết quả mong đợi | Pass |
| U085-BB-07 | request.method: P2; quyền schedule.view_widget_schedule: P1; version (tham số hoặc ?v=): P2; quyền schedule.orga_view_schedule (khi wip): P2 | event public, user anonymous (không quyền orga_view_schedule) | GET ?v=wip | Ném Http404 | Đúng như kết quả mong đợi | Pass |
| U085-BB-08 | request.method: P2; quyền schedule.view_widget_schedule: P1; version (tham số hoặc ?v=): P1; schedule cuối cùng: P2 | user có quyền view widget nhưng event chưa release schedule | GET | Ném Http404 | Đúng như kết quả mong đợi | Pass |
