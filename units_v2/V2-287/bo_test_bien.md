# V2-287 · `create_organiser_with_team` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/organiser.py` (dòng 13–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_287_create_organiser_with_team.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-287-BB-04 | Biên | `len(users) == 0` (vòng lặp 0 lần, P2) | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `users = []` | `team.members.add` gọi 0 lần; trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
| V2-287-BB-05 | Cận biên | `len(users) == 1` (vòng lặp 1 lần, min+1, P1) | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `users = [u1]` | `team.members.add` gọi 1 lần với `u1`; trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
| V2-287-BB-06 | Cận biên | `len(users) == 2` (vòng lặp 2 lần, min+2, P1) | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `users = [u1, u2]` | `team.members.add` gọi 2 lần lần lượt với `u1`, `u2`; trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
