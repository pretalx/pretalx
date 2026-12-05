# Bộ kiểm thử Hộp đen hợp nhất — V2-340 (`ComposeMailBaseView.handle_task_success`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_340_ComposeMailBaseView_handle_task_success.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `result (render_failures = result.get("render_failures", 0))` — Kiểu/bước: `datetime (ε = 1 giây)`, `nom`: `mốc thời gian giữa khoảng hợp lệ`, Biên & cận biên: int bước ±1: 0 (biên không cảnh báo), 1 (cận biên 0+1 / biên số ít), 2 (cận biên 1+1 / biên số nhiều).
  - ``result` (`render_failures = result.get("render_failures", 0)`)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `int` bước `±1`: `0` (biên không cảnh báo), `1` (cận biên `0+1` / biên số ít), `2` (cận biên `1+1` / biên số nhiều).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `result (render_failures = result.get("render_failures", 0))` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: không có key "render_failures" hoặc bằng 0 (không có lỗi render); P2: render_failures == 1 (cảnh báo số ít); P3: render_failures >= 2 (cảnh báo số nhiều) | không có | int bước ±1: 0 (biên không cảnh báo), 1 (cận biên 0+1 / biên số ít), 2 (cận biên 1+1 / biên số nhiều) |
| ``result` (`render_failures = result.get("render_failures", 0)`)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `int` bước `±1`: `0` (biên không cảnh báo), `1` (cận biên `0+1` / biên số ít), `2` (cận biên `1+1` / biên số nhiều) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-340-BB-01` | Phân hoạch | result: P1 (không có key "render_failures") | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {}) | Gọi super().handle_task_success(request, {}), không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-02` | Phân hoạch | result: P1 (render_failures == 0) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 0}) | Gọi super().handle_task_success, không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-03` | Phân hoạch | result: P2 (render_failures == 1) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 1}) | Gọi super().handle_task_success và messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-04` | Phân hoạch | result: P3 (render_failures >= 2) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 5}) | Gọi super().handle_task_success và messages.warning(request, "Could not generate 5 emails, most likely because their sessions have not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-05` | Biên | render_failures = 0 (biên không cảnh báo, P1) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 0}) | Không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-06` | Cận biên | render_failures = 1 (cận biên trên của 0 / biên số ít, P2) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 1}) | Gọi messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-07` | Cận biên | render_failures = 2 (cận biên trên của 1 / biên số nhiều, P3) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 2}) | Gọi messages.warning(request, "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
