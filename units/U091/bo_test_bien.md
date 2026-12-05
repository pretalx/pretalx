# U091 · `PretalxTable._set_columns` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 385–413)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U091_PretalxTable__set_columns.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U091-BB-06 | Biên | selected_columns: P2 – 0 phần tử | bảng cột pk,title,state,actions | _set_columns([]) | chỉ pk, actions visible; sequence = ['pk','title','state','actions'] | Đúng như kết quả mong đợi | Pass |
| U091-BB-07 | Cận biên | selected: 1 | như trên | ['state'] | state, pk, actions visible; title ẩn; sequence=['pk','state','title','actions'] | Đúng như kết quả mong đợi | Pass |
