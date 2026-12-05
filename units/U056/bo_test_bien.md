# U056 · `calculate_schedule_changes` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 166–243)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U056_calculate_schedule_changes.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U056-BB-06 | Biên | relation: P1 / count=0 | v1 và v2 giống hệt (A@R1 10:00) | calculate_schedule_changes(v2) | action 'update', count 0, các list rỗng | Đúng như kết quả mong đợi | Pass |
| U056-BB-07 | Cận biên | relation: P2 / count=1 | v2 thêm B@R1 12:00 | calculate_schedule_changes(v2) | new_talks==[slot B], count 1 | Đúng như kết quả mong đợi | Pass |
| U056-BB-08 | Cận biên | count=2 | Thêm C và hủy B cùng lúc | calculate_schedule_changes(v2) | count 2; new_talks [C], canceled_talks [B] | Đúng như kết quả mong đợi | Pass |
