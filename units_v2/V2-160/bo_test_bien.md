# U207 · `filters_to_querydict` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 366–373)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U207_filters_to_querydict.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U207-BB-05 | Biên | list: 0 | - | {'state':[]} | 'state' trong QueryDict với getlist=[] | Đúng như kết quả mong đợi | Pass |
| U207-BB-06 | Cận biên | list: 1 | - | {'state':['a']} | getlist('state')=['a'] | Đúng như kết quả mong đợi | Pass |
| U207-BB-07 | Cận biên | list: 2 (tuple) | - | {'state':(1,2)} | getlist('state')=['1','2'] | Đúng như kết quả mong đợi | Pass |
