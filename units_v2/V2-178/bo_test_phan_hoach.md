# V2-178 · `EventDashboardView.get_plugin_tiles` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 299–306)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_178_EventDashboardView_get_plugin_tiles.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``dashboard_tile.send_robust` responses`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``dashboard_tile.send_robust` responses`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `dashboard_tile.send_robust` responses | P1: rỗng `[]`; P2: chứa `response` là `list` → `extend`; P3: chứa `response` không phải `list` (vd `dict`) → `append`; P4: hỗn hợp `list` và non-`list` | không có | số lượng response: 0, 1, 2; độ dài list response: 0 (`[]`), 1 (`[t1]`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-178-BB-01 | responses: P1 (rỗng) | `self.request.event = ev` | `send_robust` trả về `[]` | Trả về `[]`, gọi `send_robust(sender=ev)` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-02 | responses: P2 (`list`) | `self.request.event = ev` | `send_robust` trả về `[("r1", [{"a": 1}, {"b": 2}])]` | Trả về `[{"a": 1}, {"b": 2}]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-03 | responses: P3 (non-`list`) | `self.request.event = ev` | `send_robust` trả về `[("r1", {"a": 1})]` | Trả về `[{"a": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-04 | responses: P4 (hỗn hợp) | `self.request.event = ev` | `send_robust` trả về `[("r1", [{"a": 1}, {"b": 2}]), ("r2", {"c": 3})]` | Trả về `[{"a": 1}, {"b": 2}, {"c": 3}]` | Đúng như kết quả mong đợi | Pass |
