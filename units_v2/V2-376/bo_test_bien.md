# U387 · `Schedule.previous_schedule` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/models/schedule.py` (dòng 114–118)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U387_Schedule_previous_schedule.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U387-BB-03 | Biên | published khác = self | v1.published == v2.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | Pass |
| U387-BB-04 | Cận biên | published khác = self-1s | v1.published = v2.published - 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | Pass |
| U387-BB-05 | Cận biên | published khác = self+1s | v1.published = v2.published + 1s (không bản nào khác) | v2.previous_schedule | None | Đúng như kết quả mong đợi | Pass |
