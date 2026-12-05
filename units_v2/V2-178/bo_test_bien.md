# V2-178 · `EventDashboardView.get_plugin_tiles` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 299–306)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_178_EventDashboardView_get_plugin_tiles.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``dashboard_tile.send_robust` responses`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``dashboard_tile.send_robust` responses` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng response: 0, 1, 2; độ dài list response: 0 (`[]`), 1 (`[t1]`) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-178-BB-05 | Biên | số receiver = 0 (min=0) | `self.request.event = ev` | `send_robust` trả về `[]` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-06 | Cận biên | số receiver = 1 (`min+1`), response là `list` rỗng (len=0) | `self.request.event = ev` | `send_robust` trả về `[("r1", [])]` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-07 | Cận biên | số receiver = 1 (`min+1`), response là `list` 1 phần tử (len=1) | `self.request.event = ev` | `send_robust` trả về `[("r1", [{"t": 1}])]` | Trả về `[{"t": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-178-BB-08 | Cận biên | số receiver = 2 (`min+2`) | `self.request.event = ev` | `send_robust` trả về `[("r1", {"t": 1}), ("r2", [{"t": 2}])]` | Trả về `[{"t": 1}, {"t": 2}]` | Đúng như kết quả mong đợi | Pass |
