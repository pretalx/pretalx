# V2-340 · `ComposeMailBaseView.handle_task_success` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 446–459)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_340_ComposeMailBaseView_handle_task_success.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``result` (`render_failures = result.get("render_failures", 0)`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``result` (`render_failures = result.get("render_failures", 0)`)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `int` bước `±1`: `0` (biên không cảnh báo), `1` (cận biên `0+1` / biên số ít), `2` (cận biên `1+1` / biên số nhiều) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-340-BB-05 | Biên | `render_failures = 0` (biên không cảnh báo, P1) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 0})` | Không gọi `messages.warning` | Đúng như kết quả mong đợi | Pass |
| V2-340-BB-06 | Cận biên | `render_failures = 1` (cận biên trên của `0` / biên số ít, P2) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 1})` | Gọi `messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.")` | Đúng như kết quả mong đợi | Pass |
| V2-340-BB-07 | Cận biên | `render_failures = 2` (cận biên trên của `1` / biên số nhiều, P3) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 2})` | Gọi `messages.warning(request, "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.")` | Đúng như kết quả mong đợi | Pass |
