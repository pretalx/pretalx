# V2-154 · `remap_filters` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/receivers.py` (dòng 86–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_154_remap_filters.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-154-BB-06 | Biên | `len(filters) = 0` (min, vòng lặp 0 lần) | Các map rỗng | `remap_filters({}, **maps)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-07 | Cận biên | `len(filters) = 1` (min+1, vòng lặp 1 lần) | `track_map={1: obj(pk=10)}` | `remap_filters({'track': ['1']}, **maps)` | `{'track': ['10']}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-08 | Cận biên | `len(filters) = 2` (nhiều phần tử, vòng lặp 2 lần) | `track_map={1: obj(pk=10)}`, `tag_map={2: obj(pk=20)}` | `remap_filters({'track': ['1'], 'tags': ['2']}, **maps)` | `{'track': ['10'], 'tags': ['20']}` | Đúng như kết quả mong đợi | Pass |
