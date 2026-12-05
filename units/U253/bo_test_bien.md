# U253 · `Availability.union` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/models/availability.py` (dòng 144–161)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U253_Availability_union.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U253-BB-04 | Biên | availabilities: P1 / 0 |  | Availability.union([]) | [] | Đúng như kết quả mong đợi | Pass |
| U253-BB-05 | Biên | availabilities: P5 / kề nhau (khoảng cách 0) |  | union([10-11, 11-12]) | [10:00-12:00] | Đúng như kết quả mong đợi | Pass |
| U253-BB-06 | Cận biên | availabilities: P2 / 1 |  | union([A 10:00-11:00]) | [A] | Đúng như kết quả mong đợi | Pass |
| U253-BB-07 | Cận biên | availabilities: P4 / chồng 1s |  | union([10:00-11:00, 10:59:59-12:00]) | [10:00-12:00] | Đúng như kết quả mong đợi | Pass |
| U253-BB-08 | Cận biên | availabilities: P3 / cách 1s |  | union([10:00-11:00, 11:00:01-12:00]) | 2 phần tử | Đúng như kết quả mong đợi | Pass |
