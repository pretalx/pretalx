# U172 · `TalkList.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 311–338)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U172_TalkList_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U172-BB-10 | Biên | duration: D2 / duration=0 (min-1) | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'room':5,'duration':0} | duration truyền vào create_slot = None (0 falsy); 200 | Đúng như kết quả mong đợi | Pass |
| U172-BB-11 | Cận biên | duration: D1 / duration=1 (min) | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'room':5,'duration':1} | create_slot nhận duration=1; slot dài 1 phút; 200 | Đúng như kết quả mong đợi | Pass |
