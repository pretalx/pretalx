# V2-340 · `ComposeMailBaseView.handle_task_success` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 446–459)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_340_ComposeMailBaseView_handle_task_success.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``result` (`render_failures = result.get("render_failures", 0)`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``result` (`render_failures = result.get("render_failures", 0)`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `result` (`render_failures = result.get("render_failures", 0)`) | P1: không có key `"render_failures"` hoặc bằng `0` (không có lỗi render); P2: `render_failures == 1` (cảnh báo số ít); P3: `render_failures >= 2` (cảnh báo số nhiều) | không có | `int` bước `±1`: `0` (biên không cảnh báo), `1` (cận biên `0+1` / biên số ít), `2` (cận biên `1+1` / biên số nhiều) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-340-BB-01 | `result`: P1 (không có key `"render_failures"`) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {})` | Gọi `super().handle_task_success(request, {})`, không gọi `messages.warning` | Đúng như kết quả mong đợi | Pass |
| V2-340-BB-02 | `result`: P1 (`render_failures == 0`) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 0})` | Gọi `super().handle_task_success`, không gọi `messages.warning` | Đúng như kết quả mong đợi | Pass |
| V2-340-BB-03 | `result`: P2 (`render_failures == 1`) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 1})` | Gọi `super().handle_task_success` và `messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.")` | Đúng như kết quả mong đợi | Pass |
| V2-340-BB-04 | `result`: P3 (`render_failures >= 2`) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 5})` | Gọi `super().handle_task_success` và `messages.warning(request, "Could not generate 5 emails, most likely because their sessions have not been scheduled yet.")` | Đúng như kết quả mong đợi | Pass |
