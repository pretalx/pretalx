# U082 · `_overlapping_pks` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 239–261)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U082_overlapping_pks.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U082-BB-06 | Biên | entries: P1 / 0 |  | list(_overlapping_pks([], None)) | [] | Đúng như kết quả mong đợi | Pass |
| U082-BB-07 | Biên | relation: P2 / kề nhau (start_b=end_a) |  | [(1,10:00,12:00),(2,12:00,13:00)], None | [] | Đúng như kết quả mong đợi | Pass |
| U082-BB-08 | Cận biên | entries: P2 / 1 |  | [(1,10:00,12:00)], None | [] | Đúng như kết quả mong đợi | Pass |
| U082-BB-09 | Cận biên | relation: P1 / chồng 1s (start_b=end_a-1s) |  | [(1,10:00,12:00),(2,11:59:59,13:00)], None | [1, 2] | Đúng như kết quả mong đợi | Pass |
| U082-BB-10 | Cận biên | relation: P3 / rời (start_b=end_a+1s) |  | [(1,10:00,12:00),(2,12:00:01,13:00)], None | [] | Đúng như kết quả mong đợi | Pass |
