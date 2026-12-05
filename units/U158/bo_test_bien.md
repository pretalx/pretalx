# U158 · `datetimerange` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/datetimerange.py` (dòng 49–74)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U158_datetimerange.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U158-BB-06 | Biên | cùng ngày (theo timezone hiện hành): end = 23:59:59 cùng ngày (P1) | timezone UTC | start=2025-05-01 10:00, end=2025-05-01 23:59:59 | Dùng định dạng cùng ngày, separator '–' | Đúng như kết quả mong đợi | Pass |
| U158-BB-07 | Cận biên | cùng ngày (theo timezone hiện hành): end = 00:00:00 ngày kế (P2) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:00 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | Pass |
