# U057 · `_handle_submission_move` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 246–286)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U057_handle_submission_move.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U057-BB-04 | Biên | diff=0 (P2), moved | Submission S: old [(R1,10:00)], new [(R2,10:00)] | _handle_submission_move(S, old, new) | new=[], canceled=[], moved=[{submission:S, old_room:R1, new_room:R2, old_start=new_start=10:00 local, new_info:str(R2.speaker_info), new_slot:slot mới}] | Đúng như kết quả mong đợi | Pass |
| U057-BB-05 | Cận biên | diff=1 (P1) | old [(R1,10),(R1,12)], new [(R1,10)] | _handle_submission_move(S, old, new) | canceled=[slot cũ 12:00], new=[], moved=[] | Đúng như kết quả mong đợi | Pass |
| U057-BB-06 | Cận biên | diff=-1 (P3) | old [(R1,10)], new [(R1,10),(R2,14)] | _handle_submission_move(S, old, new) | new=[slot mới R2 14:00], canceled=[], moved=[] | Đúng như kết quả mong đợi | Pass |
