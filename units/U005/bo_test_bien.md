# U005 · `_deserialize_changes` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 63–163)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U005_deserialize_changes.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U005-BB-11 | Biên | số item: 0 (tất cả rỗng) |  | {'count':0,'action':'update','new_talks':[],'canceled_talks':[],'moved_talks':[]} | Trả về dict cùng count/action, 3 list rỗng; 0 truy vấn DB | Đúng như kết quả mong đợi | Pass |
| U005-BB-12 | Cận biên | new_canceled: P1 / số item: 1 | Slot S1 (id 5) của submission ABC event E | {'count':1,'action':'update','new_talks':[{'id':5,'submission_code':'ABC'}],'canceled_talks':[],'moved_talks':[]} | new_talks==[S1]; canceled_talks, moved_talks rỗng | Đúng như kết quả mong đợi | Pass |
