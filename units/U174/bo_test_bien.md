# U174 · `merged_speaker_availabilities` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/availability.py` (dòng 24–53)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U174_merged_speaker_availabilities.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U174-BB-04 | Biên | speaker_sets: P1 / 0 | Talk T1 có speaker không availability | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | Pass |
| U174-BB-05 | Cận biên | speaker_sets: P2 / 1 | Speaker A có avail 10:00-12:00 và 11:00-13:00 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-13:00] (union) | Đúng như kết quả mong đợi | Pass |
| U174-BB-06 | Cận biên | speaker_sets: P3 / 2 (giao nhau) | A: 10-14; B: 12-16 | merged_speaker_availabilities(schedule) (talk có A,B) | result[T1.id] == [Availability 12:00-14:00] | Đúng như kết quả mong đợi | Pass |
