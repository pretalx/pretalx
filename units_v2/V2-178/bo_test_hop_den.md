# Bộ kiểm thử Hộp đen hợp nhất — V2-178 (`EventDashboardView.get_plugin_tiles`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_178_EventDashboardView_get_plugin_tiles.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - ``dashboard_tile.send_robust` responses` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng response: 0, 1, 2; độ dài list response: 0 (`[]`), 1 (`[t1]`).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| ``dashboard_tile.send_robust` responses` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng response: 0, 1, 2; độ dài list response: 0 (`[]`), 1 (`[t1]`) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-178-BB-01` | Phân hoạch yếu | responses: P1 (rỗng) | self.request.event = ev | send_robust trả về [] | Trả về [], gọi send_robust(sender=ev) | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-02` | Phân hoạch yếu | responses: P2 (list) | self.request.event = ev | send_robust trả về [("r1", [{"a": 1}, {"b": 2}])] | Trả về [{"a": 1}, {"b": 2}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-03` | Phân hoạch yếu | responses: P3 (non-list) | self.request.event = ev | send_robust trả về [("r1", {"a": 1})] | Trả về [{"a": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-04` | Phân hoạch yếu | responses: P4 (hỗn hợp) | self.request.event = ev | send_robust trả về [("r1", [{"a": 1}, {"b": 2}]), ("r2", {"c": 3})] | Trả về [{"a": 1}, {"b": 2}, {"c": 3}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-05` | Biên | số receiver = 0 (min=0) | self.request.event = ev | send_robust trả về [] | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-06` | Cận biên | số receiver = 1 (min+1), response là list rỗng (len=0) | self.request.event = ev | send_robust trả về [("r1", [])] | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-07` | Cận biên | số receiver = 1 (min+1), response là list 1 phần tử (len=1) | self.request.event = ev | send_robust trả về [("r1", [{"t": 1}])] | Trả về [{"t": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-178-BB-08` | Cận biên | số receiver = 2 (min+2) | self.request.event = ev | send_robust trả về [("r1", {"t": 1}), ("r2", [{"t": 2}])] | Trả về [{"t": 1}, {"t": 2}] | Đúng như kết quả mong đợi | **Pass** |
