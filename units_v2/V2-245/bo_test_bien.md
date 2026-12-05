# V2-245 · `HtmlDateTimeInput.format_value` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 547–550)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_245_HtmlDateTimeInput_format_value.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-245-BB-06 | Cận biên | `value`: `2025-12-31 23:59:59` (trước giao thừa -1 giây) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2025, 12, 31, 23, 59, 59))` | `"2025-12-31T23:59"` | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-07 | Biên | `value`: `2026-01-01 00:00:00` (đầu ngày/năm mới) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2026, 1, 1, 0, 0, 0))` | `"2026-01-01T00:00"` | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-08 | Cận biên | `value`: `2026-01-01 00:00:01` (sau giao thừa +1 giây) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2026, 1, 1, 0, 0, 1))` | `"2026-01-01T00:00"` | Đúng như kết quả mong đợi | Pass |
