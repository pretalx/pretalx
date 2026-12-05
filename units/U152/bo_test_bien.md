# U152 · `FunctionOrderMixin.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 62–85)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U152_FunctionOrderMixin___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U152-BB-08 | Biên | list: 0 | - | order_by=[] | order_function_lookup={}; super nhận [] | Đúng như kết quả mong đợi | Pass |
| U152-BB-09 | Cận biên | list: 1 | - | order_by=['name'] | order_by=('name',), lookup={} | Đúng như kết quả mong đợi | Pass |
