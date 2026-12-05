# U004 · `build_widget_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/interfaces/widget.py` (dòng 9–145)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U004_build_widget_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U004-BB-04 | Biên | filter_updated = updated | T.updated=2026-06-01 12:00:00 | filter_updated=12:00:00 | T có trong talks | Đúng như kết quả mong đợi | Pass |
| U004-BB-05 | Cận biên | filter_updated: updated = filter-1s | T.updated=11:59:59 | filter_updated=12:00:00 | T không có | Đúng như kết quả mong đợi | Pass |
| U004-BB-06 | Cận biên | filter_updated: updated = filter+1s | T.updated=12:00:01 | filter_updated=12:00:00 | T có trong talks | Đúng như kết quả mong đợi | Pass |
