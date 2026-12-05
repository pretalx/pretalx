# V2-317 · `SubmissionValuesMixin.column_prefetches` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 116–129)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_317_SubmissionValuesMixin_column_prefetches.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-317-BB-06 | Biên | `len(columns) = 0` (tập rỗng, 0 cột slot) | `self.event = event` | `column_prefetches(set())` | `[]`, không gọi `current_slots_prefetch` | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-07 | Biên | `len(columns & slot_columns) = 1` (1 cột slot tối thiểu) | `self.event = event`; stub `current_slots_prefetch(event) -> slot_pf` | `column_prefetches({"start"})` | `[slot_pf]`, gọi `current_slots_prefetch` đúng 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-08 | Cận biên | `len(columns & slot_columns) = 2` (min+1 cột slot) | `self.event = event`; stub `current_slots_prefetch(event) -> slot_pf` | `column_prefetches({"start", "end_date"})` | `[slot_pf]`, vẫn chỉ gọi `current_slots_prefetch` đúng 1 lần | Đúng như kết quả mong đợi | Pass |
