# V2-244 · `HtmlDateInput.format_value` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 525–528)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_244_HtmlDateInput_format_value.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-244-BB-07 | Cận biên | `value`: `2024-02-28` (trước ngày nhuận -1 ngày) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 2, 28))` | `"2024-02-28"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-08 | Biên | `value`: `2024-02-29` (ngày nhuận cuối tháng 2) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 2, 29))` | `"2024-02-29"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-09 | Cận biên | `value`: `2024-03-01` (sau ngày nhuận +1 ngày) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 3, 1))` | `"2024-03-01"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-10 | Biên | `value`: `2024-12-31` (ngày cuối năm) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2024, 12, 31))` | `"2024-12-31"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-11 | Cận biên | `value`: `2025-01-01` (ngày đầu năm +1 ngày) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2025, 1, 1))` | `"2025-01-01"` | Đúng như kết quả mong đợi | Pass |
