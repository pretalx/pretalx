# U081 · `_serialize_changes` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 16–60)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U081_serialize_changes.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U081-BB-04 | Biên | new_canceled: số phần tử=0 |  | {'count':0,'action':'create','new_talks':[],'canceled_talks':[],'moved_talks':[]} | {'count':0,'action':'create','new_talks':[],'canceled_talks':[],'moved_talks':[]} | Đúng như kết quả mong đợi | Pass |
| U081-BB-05 | Cận biên | new_canceled: P1 / số phần tử=1 | Slot id=5, submission code 'ABC' | new_talks=[slot5] | new_talks == [{'id':5,'submission_code':'ABC'}] | Đúng như kết quả mong đợi | Pass |
