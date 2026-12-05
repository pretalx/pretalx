# U346 · `OrgaTableMixin._clamp_page_size` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/generic.py` (dòng 688–693)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U346_OrgaTableMixin__clamp_page_size.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U346-BB-04 | Biên | size: 250 | MAX_PAGINATION_LIMIT=250, view không có max_page_size | size=250 | Trả 250 | Đúng như kết quả mong đợi | Pass |
| U346-BB-05 | Biên | max_page_size: 0 | view.max_page_size=0 | size=10 | Trả 10 (0 coi như không giới hạn) | Đúng như kết quả mong đợi | Pass |
| U346-BB-06 | Cận biên | size: 249 | MAX_PAGINATION_LIMIT=250, view không có max_page_size | size=249 | Trả 249 | Đúng như kết quả mong đợi | Pass |
| U346-BB-07 | Cận biên | size: 251 | MAX_PAGINATION_LIMIT=250, view không có max_page_size | size=251 | Trả 250 | Đúng như kết quả mong đợi | Pass |
| U346-BB-08 | Cận biên | max_page_size: 1 | view.max_page_size=1 | size=10 | Trả 1 | Đúng như kết quả mong đợi | Pass |
