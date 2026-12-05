# U133 · `_remap_filter` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/receivers.py` (dòng 65–83)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U133_remap_filter.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U133-BB-09 | Biên | values: số phần tử 0 | - | _remap_filter('track', [], ...) | Trả về ('track', []) | Đúng như kết quả mong đợi | Pass |
| U133-BB-10 | Cận biên | values: số phần tử 1 | track_map={1: Track(pk=11)} | _remap_filter('track', [1], ...) | Trả về ('track', ['11']) | Đúng như kết quả mong đợi | Pass |
