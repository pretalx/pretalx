# U362 · `SubmitterAccessCodeTable.value_submission_types` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 83–86)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U362_SubmitterAccessCodeTable_value_submission_types.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U362-BB-03 | Biên | số loại: 1 | gắn type 'Talk' | value_submission_types(record) | ['Talk'] | Đúng như kết quả mong đợi | Pass |
| U362-BB-04 | Cận biên | số loại: 2 | gắn 'Talk','Workshop' | value_submission_types(record) | List 2 phần tử chứa 'Talk' và 'Workshop' (giá trị name, có thể là LazyI18nString) | Đúng như kết quả mong đợi | Pass |
