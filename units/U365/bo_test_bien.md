# U365 · `SpeakerTable.value_has_arrived` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 285–288)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U365_SpeakerTable_value_has_arrived.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U365-BB-04 | Biên | count: 1 | accepted_submission_count=1, has_arrived=True | value_has_arrived(record) | True | Đúng như kết quả mong đợi | Pass |
| U365-BB-05 | Cận biên | count: 0 | accepted_submission_count=0, has_arrived=True | value_has_arrived(record) | None (bỏ qua has_arrived) | Đúng như kết quả mong đợi | Pass |
| U365-BB-06 | Cận biên | count: 2 | accepted_submission_count=2, has_arrived=False | value_has_arrived(record) | False | Đúng như kết quả mong đợi | Pass |
