# U208 · `PretalxTable._reflect_data_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 277–288)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U208_PretalxTable__reflect_data_ordering.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U208-BB-05 | Biên | data.data.query.order_by: P2 – 0 phần tử | queryset không order_by | table._reflect_data_ordering() | _order_by không đổi | Đúng như kết quả mong đợi | Pass |
| U208-BB-06 | Cận biên | data.data.query.order_by: P4 – 1 phần tử ['pk'] | queryset.order_by('pk') | table._reflect_data_ordering() | _order_by không đổi (không có segment) | Đúng như kết quả mong đợi | Pass |
