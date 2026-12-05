# U361 · `SubmitterAccessCodeTable.render_maximum_uses` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 77–78)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U361_SubmitterAccessCodeTable_render_maximum_uses.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U361-BB-03 | Biên | maximum_uses: 1 (min) | maximum_uses=1 | render_maximum_uses(record) | 1 | Đúng như kết quả mong đợi | Pass |
| U361-BB-04 | Cận biên | maximum_uses: 0 (min-1) | maximum_uses=0 | render_maximum_uses(record) | '∞' | Đúng như kết quả mong đợi | Pass |
| U361-BB-05 | Cận biên | maximum_uses: 2 (min+1) | maximum_uses=2 | render_maximum_uses(record) | 2 | Đúng như kết quả mong đợi | Pass |
