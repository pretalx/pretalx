# V2-027 · `compute_signup_warnings` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 353–449)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_027_compute_signup_warnings.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-027-BB-07 | Cận biên | `room_capacity = current_capacity - 1` (`29 < 30`) | `room_capacity=29, explicit_capacity=30, signup_count=0` | `compute_signup_warnings(schedule)` | `signup_room_too_large == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-08 | Biên | `room_capacity = current_capacity` (`30 == 30`) | `room_capacity=30, explicit_capacity=30, signup_count=0` | `compute_signup_warnings(schedule)` | `signup_room_too_large == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-09 | Cận biên | `room_capacity = current_capacity + 1` (`31 > 30`) | `room_capacity=31, explicit_capacity=30, signup_count=0` | `compute_signup_warnings(schedule)` | `len(signup_room_too_large) == 1` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-10 | Cận biên | `signup_count = room_capacity - 1` (`29 < 30`) | `room_capacity=30, explicit_capacity=None, signup_count=29` | `compute_signup_warnings(schedule)` | `signup_overfull == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-11 | Biên | `signup_count = room_capacity` (`30 == 30`) | `room_capacity=30, explicit_capacity=None, signup_count=30` | `compute_signup_warnings(schedule)` | `signup_overfull == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-12 | Cận biên | `signup_count = room_capacity + 1` (`31 > 30`) | `room_capacity=30, explicit_capacity=None, signup_count=31` | `compute_signup_warnings(schedule)` | `len(signup_overfull) == 1` | Đúng như kết quả mong đợi | Pass |
