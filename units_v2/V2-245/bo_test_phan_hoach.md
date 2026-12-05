# V2-245 · `HtmlDateTimeInput.format_value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 547–550)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_245_HtmlDateTimeInput_format_value.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: `dt.datetime` → định dạng `"YYYY-MM-DDTHH:MM"`; P2: `dt.date` (không phải `datetime`) → trả về nguyên `value`; P3: `str` → trả về nguyên chuỗi; P4: `None` hoặc `""` (falsy) → trả về nguyên `value` | không có | mốc chuyển ngày/năm (`YYYY-MM-DD HH:MM:SS`, bước `±1 giây`): `2025-12-31 23:59:59`, `2026-01-01 00:00:00`, `2026-01-01 00:00:01` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-245-BB-01 | `value`: P1 (`dt.datetime`) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2025, 5, 9, 14, 5, 30))` | `"2025-05-09T14:05"` | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-02 | `value`: P2 (`dt.date`) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2025, 5, 9))` | `dt.date(2025, 5, 9)` (trả về nguyên đối tượng) | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-03 | `value`: P3 (`str`) | Khởi tạo đối tượng `self` giả | `format_value("2025-05-09T14:05")` | `"2025-05-09T14:05"` | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-04 | `value`: P4 (`None`) | Khởi tạo đối tượng `self` giả | `format_value(None)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-245-BB-05 | `value`: P4 (`""`) | Khởi tạo đối tượng `self` giả | `format_value("")` | `""` | Đúng như kết quả mong đợi | Pass |
