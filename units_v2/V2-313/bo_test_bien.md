# V2-313 · `OutboxMailTable.value_to_recipients` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/mail.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_313_OutboxMailTable_value_to_recipients.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-313-BB-05 | Biên | `len(to_speakers) = 0`, `len(record.to) = 0` (`""`) | `to_speakers=[]`, `record.to=""` | `value_to_recipients(record)` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-06 | Cận biên | `len(to_speakers) = 1`, `len(record.to) = 0` (`""`) | `to_speakers=[Alice]`, `record.to=""` | `value_to_recipients(record)` | Trả về `["Alice"]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-07 | Cận biên | `len(to_speakers) = 0`, `len(record.to) = 1` (`"a"`) | `to_speakers=[]`, `record.to="a"` | `value_to_recipients(record)` | Trả về `["a"]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-08 | Cận biên | `len(to_speakers) = 2`, `len(record.to) = 1` (`"a"`) | `to_speakers=[Alice, Bob]`, `record.to="a"` | `value_to_recipients(record)` | Trả về `["Alice", "Bob", "a"]` | Đúng như kết quả mong đợi | Pass |
