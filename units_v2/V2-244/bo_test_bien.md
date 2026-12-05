# V2-244 · `HtmlDateInput.format_value` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 525–528)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_244_HtmlDateInput_format_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``value``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``value`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | ngày chuyển năm/năm nhuận (`YYYY-MM-DD`, bước `±1 ngày`): `2024-02-28`, `2024-02-29`, `2024-03-01`, `2024-12-31`, `2025-01-01` | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-244-BB-07 | Cận biên | `value`: `2024-02-28` (trước ngày nhuận -1 ngày) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 2, 28))` | `"2024-02-28"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-08 | Biên | `value`: `2024-02-29` (ngày nhuận cuối tháng 2) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 2, 29))` | `"2024-02-29"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-09 | Cận biên | `value`: `2024-03-01` (sau ngày nhuận +1 ngày) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 3, 1))` | `"2024-03-01"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-10 | Biên | `value`: `2024-12-31` (ngày cuối năm) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 12, 31))` | `"2024-12-31"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-11 | Cận biên | `value`: `2025-01-01` (ngày đầu năm +1 ngày) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2025, 1, 1))` | `"2025-01-01"` | Đúng như kết quả mong đợi | Pass |
