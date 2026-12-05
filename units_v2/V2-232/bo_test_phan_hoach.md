# V2-232 · `SubmissionsEditView.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 539–549)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_232_SubmissionsEditView_get.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `is_htmx(request)` (header `HX-Request`) | P1: `True` (request HTMX); P2: `False` (request thường) | không có | không có biên số – kiểu bool |
| `get_htmx_target(request)` (header `HX-Target`) | P1: bắt đầu bằng `"table-content"` (vd. `"table-content"`, `"table-content-signups"`); P2: không bắt đầu bằng `"table-content"` (vd. `"other-panel"`, `""`) | không có | không có biên số – kiểm tra tiền tố chuỗi |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-232-BB-01 | `is_htmx`: P1; `HX-Target`: P1 | `HX-Request: true`, `HX-Target: table-content-1`, path `/ev/me/submissions/ABC/?sort=state` | `view.get(request)` | Render `"common/includes/table.html#table-content"` với `{"table": signup_table}`, đặt `self.object`, gắn `HX-Push-Url` bằng full path | Đúng như kết quả mong đợi | Pass |
| V2-232-BB-02 | `is_htmx`: P1; `HX-Target`: P2 | `HX-Request: true`, `HX-Target: sidebar` | `view.get(request)` | Ủy quyền và trả về kết quả từ `super().get(request)` | Đúng như kết quả mong đợi | Pass |
| V2-232-BB-03 | `is_htmx`: P2; `HX-Target`: P1 | Không có `HX-Request`, `HX-Target: table-content` | `view.get(request)` | Ủy quyền và trả về kết quả từ `super().get(request)` | Đúng như kết quả mong đợi | Pass |
