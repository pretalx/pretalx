# U186 · `PretalxTable._validate_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 422–433)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U186_PretalxTable__validate_ordering.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U186-BB-06 | Biên | hợp lệ: 0 (P3,P4) | - | ['unknown','pk','actions'] | None | Đúng như kết quả mong đợi | Pass |
| U186-BB-07 | Cận biên | hợp lệ: 1 | title sortable | ['-title'] | ['-title'] | Đúng như kết quả mong đợi | Pass |
| U186-BB-08 | Cận biên | hợp lệ: 2 | title,state sortable | ['title','-state'] | ['title','-state'] | Đúng như kết quả mong đợi | Pass |
