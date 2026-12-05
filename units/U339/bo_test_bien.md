# U339 · `TableFilterSet.filtered_count` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 602–605)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U339_TableFilterSet_filtered_count.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U339-BB-03 | Biên | count: 0 | filter() trả qs rỗng | filterset.filtered_count | 0 | Đúng như kết quả mong đợi | Pass |
| U339-BB-04 | Cận biên | count: 1 | 1 bản ghi khớp | filterset.filtered_count | 1 | Đúng như kết quả mong đợi | Pass |
