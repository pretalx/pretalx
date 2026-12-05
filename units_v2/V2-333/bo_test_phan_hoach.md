# V2-333 · `EventReviewSettings.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/event.py` (dòng 337–346)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_333_EventReviewSettings_get.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request` (trạng thái `is_htmx(request)`) | P1: `True` (HTMX request); P2: `False` (request thường) | không có | không có biên số – chỉ phân hoạch |
| `request` (giá trị `get_htmx_target(request)`) | P1: bắt đầu bằng `"table-content"` (vd `"table-content"`, `"table-content-main"`); P2: không bắt đầu bằng `"table-content"` (vd `"sidebar"`, `""`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-333-BB-01 | `is_htmx`: P1; target: P1 (khớp chính xác) | `is_htmx` trả `True`, `get_htmx_target` trả `"table-content"`, `request.get_full_path()` trả `"/orga/event/e/settings/review/?page=2"` | `view.get(request)` | Gọi `render(request, "common/includes/table.html#table-content", {"table": view.table})`, gắn `response["HX-Push-Url"] = "/orga/event/e/settings/review/?page=2"`, trả về `response` | Đúng như kết quả mong đợi | Pass |
| V2-333-BB-02 | `is_htmx`: P1; target: P1 (tiền tố `"table-content-"`) | `is_htmx` trả `True`, `get_htmx_target` trả `"table-content-scores"`, `request.get_full_path()` trả `"/orga/event/e/settings/review/"` | `view.get(request)` | Render partial bảng và gắn `response["HX-Push-Url"] = "/orga/event/e/settings/review/"` | Đúng như kết quả mong đợi | Pass |
| V2-333-BB-03 | `is_htmx`: P1; target: P2 | `is_htmx` trả `True`, `get_htmx_target` trả `"sidebar"` | `view.get(request)` | Không gọi `render`, gọi và trả về `super().get(request)` | Đúng như kết quả mong đợi | Pass |
| V2-333-BB-04 | `is_htmx`: P2 | `is_htmx` trả `False` | `view.get(request)` | Không gọi `get_htmx_target` và `render`, gọi và trả về `super().get(request)` | Đúng như kết quả mong đợi | Pass |
