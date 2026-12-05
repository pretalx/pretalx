# U090 · `PretalxTable.order_by` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 306–335)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U090_PretalxTable_order_by.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U090-BB-07 | Biên | len cũ: 2 | applied True; _order_by=('state','-track') | order_by='-title' | _order_by == ('-title','-track') | Đúng như kết quả mong đợi | Pass |
| U090-BB-08 | Biên | tổng: 5 | _order_by cũ 5 mức a,b,c,d,e | order_by='f' | ('f','b','c','d','e') | Đúng như kết quả mong đợi | Pass |
| U090-BB-09 | Cận biên | số alias hợp lệ & len(_order_by) cũ: P2 – len cũ=1 | applied True; _order_by=('state',) | order_by='title' | _order_by == ('title',) | Đúng như kết quả mong đợi | Pass |
| U090-BB-10 | Cận biên | tổng: 6 | _order_by cũ 6 mức a..f (cột g tồn tại) | order_by='g' | ('g','b','c','d','e') (cắt MAX_SORT_LEVELS=5) | Đúng như kết quả mong đợi | Pass |
