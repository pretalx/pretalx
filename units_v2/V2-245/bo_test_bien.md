# V2-245 · `HtmlDateTimeInput.format_value` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 547–550)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_245_HtmlDateTimeInput_format_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``value``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``value`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | mốc chuyển ngày/năm (`YYYY-MM-DD HH:MM:SS`, bước `±1 giây`): `2025-12-31 23:59:59`, `2026-01-01 00:00:00`, `2026-01-01 00:00:01` | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-245-BB-06 | Cận biên | `value`: `2025-12-31 23:59:59` (trước giao thừa -1 giây) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2025, 12, 31, 23, 59, 59))` | `"2025-12-31T23:59"` | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-07 | Biên | `value`: `2026-01-01 00:00:00` (đầu ngày/năm mới) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2026, 1, 1, 0, 0, 0))` | `"2026-01-01T00:00"` | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-08 | Cận biên | `value`: `2026-01-01 00:00:01` (sau giao thừa +1 giây) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2026, 1, 1, 0, 0, 1))` | `"2026-01-01T00:00"` | Đúng như kết quả mong đợi | Pass |
