# U234 · `PretalxTable.current_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 362–371)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U234_PretalxTable_current_ordering.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U234-BB-03 | Biên | self.order_by: P1 – 0 trường | table.order_by rỗng | table.current_ordering | [] | Đúng như kết quả mong đợi | Pass |
| U234-BB-04 | Cận biên | số trường: 1, P2 | order_by=('title',) | table.current_ordering | [{'column':'title','direction':'asc'}] | Đúng như kết quả mong đợi | Pass |
| U234-BB-05 | Cận biên | số trường: 2 | order_by=('-state','title') | table.current_ordering | [{'column':'state','direction':'desc'},{'column':'title','direction':'asc'}] | Đúng như kết quả mong đợi | Pass |
