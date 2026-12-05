# U043 · `FrabJsonExporter._get_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 199–313)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U043_FrabJsonExporter__get_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U043-BB-04 | Biên | daysCount: 1, không talk | Event 1 ngày, schedule rỗng | exporter._get_data() | daysCount 1; days 1 phần tử với rooms {} | Đúng như kết quả mong đợi | Pass |
| U043-BB-05 | Cận biên | daysCount: 2 | Event date_from=2026-06-10, date_to=2026-06-11, schedule rỗng | exporter._get_data() | daysCount 2; days 2 phần tử | Đúng như kết quả mong đợi | Pass |
