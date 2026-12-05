# U145 · `_signup_capacity_warnings` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 138–168)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U145_signup_capacity_warnings.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U145-BB-08 | Biên | so_sanh: P1 / room=50 (=cap) | Flag bật; annotated True; cap 50 | room.capacity=50 | [] | Đúng như kết quả mong đợi | Pass |
| U145-BB-09 | Cận biên | so_sanh: P1 / room=51 (cap+1) | Flag bật; annotated True; cap 50 | room.capacity=51 | [] | Đúng như kết quả mong đợi | Pass |
| U145-BB-10 | Cận biên | so_sanh: P2 / room=49 (cap-1) | Flag bật; annotated True; cap 50; room name 'Hall' | room.capacity=49 | [{'type':'signup_room_too_small','message':'Room “Hall” has less space (49) than the session’s signup capacity (50).','url': submission.orga_urls.base}] | Đúng như kết quả mong đợi | Pass |
