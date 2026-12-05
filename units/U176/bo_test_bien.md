# U176 · `TalkSlot.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 138–154)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U176_TalkSlot_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U176-BB-05 | Biên | start: P2 / =datetime_from | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=2026-06-10 00:00:00, end=06-10 10:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U176-BB-06 | Biên | end: P2 / =start | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=end=06-10 10:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U176-BB-07 | Cận biên | start: P3 / from-1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=2026-06-09 23:59:59, end=06-10 10:00 | ValidationError {'start': ['Scheduled times cannot be before the event starts.']} | Đúng như kết quả mong đợi | Pass |
| U176-BB-08 | Cận biên | start: P2 / from+1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=2026-06-10 00:00:01, end=06-10 10:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U176-BB-09 | Cận biên | end: P3 / to+1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=06-12 23:00, end=2026-06-13 00:00:00 | ValidationError {'end': ['Scheduled times cannot be after the event ends.']} | Đúng như kết quả mong đợi | Pass |
| U176-BB-10 | Cận biên | end: P4 / start-1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=06-10 10:00:00, end=06-10 09:59:59 | ValidationError {'end': ['The end time has to be after the start time.']} | Đúng như kết quả mong đợi | Pass |
| U176-BB-11 | Cận biên | end: P2 / start+1s | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=06-10 10:00:00, end=06-10 10:00:01 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
