# V2-116 · `collect_signal` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 13–20)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_116_collect_signal.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``signal` (kết quả `send_robust(**kwargs)`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``kwargs``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``signal` (kết quả `send_robust(**kwargs)`)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `send_robust`: 0, 1, 2; độ dài `response` khi là `list`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``kwargs`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-116-BB-07 | Biên | số phần tử `send_robust`: 0 (min, vòng lặp 0 lần) | signal trả về `[]` | `collect_signal(signal, {})` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-08 | Cận biên | số phần tử `send_robust`: 1 (min+1, vòng lặp 1 lần) | signal trả về `[("r1", "only")]` | `collect_signal(signal, {})` | `["only"]` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-09 | Cận biên | số phần tử `send_robust`: 2 (vòng lặp 2 lần) | signal trả về `[("r1", "first"), ("r2", "second")]` | `collect_signal(signal, {})` | `["first", "second"]` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-10 | Biên | độ dài `response` khi là `list`: 0 (min) | signal trả về `[("r1", [])]` | `collect_signal(signal, {})` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-11 | Cận biên | độ dài `response` khi là `list`: 1 (min+1) | signal trả về `[("r1", ["x"])]` | `collect_signal(signal, {})` | `["x"]` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-12 | Cận biên | độ dài `response` khi là `list`: 2 (1 hợp lệ + 1 `Exception`) | signal trả về `[("r1", ["x", KeyError("k")])]` | `collect_signal(signal, {})` | `["x"]` | Đúng như kết quả mong đợi | Pass |
