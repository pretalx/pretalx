# U177 · `validate_slot_within_event` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/validators/slot.py` (dòng 8–14)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U177_validate_slot_within_event.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U177-BB-04 | Biên | value: P2 / from | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=2026-06-10 00:00:00+02:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U177-BB-05 | Biên | value: P2 / to | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=2026-06-12 23:59:59+02:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U177-BB-06 | Cận biên | value: P3 / from-1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=2026-06-09 23:59:59+02:00 | ValidationError 'Scheduled times cannot be before the event starts.' | Đúng như kết quả mong đợi | Pass |
| U177-BB-07 | Cận biên | value: P2 / from+1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=2026-06-10 00:00:01+02:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U177-BB-08 | Cận biên | value: P2 / to-1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=2026-06-12 23:59:58+02:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U177-BB-09 | Cận biên | value: P4 / to+1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=2026-06-13 00:00:00+02:00 | ValidationError 'Scheduled times cannot be after the event ends.' | Đúng như kết quả mong đợi | Pass |
