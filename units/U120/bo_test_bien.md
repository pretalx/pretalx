# U120 · `Event.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/models/event.py` (dòng 465–481)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U120_Event_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U120-BB-07 | Biên | date: date_from == date_to | - | date_from=date_to=2026-06-12 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U120-BB-08 | Cận biên | date: date_from = date_to - 1 ngày | - | date_from=2026-06-11, date_to=2026-06-12 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U120-BB-09 | Cận biên | date: date_from = date_to + 1 ngày | - | date_from=2026-06-13, date_to=2026-06-12 | ValidationError {'date_from': phrases.orga.event_date_start_invalid} | Đúng như kết quả mong đợi | Pass |
