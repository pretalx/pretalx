# U192 · `shred_user` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/domain/user.py` (dòng 105–131)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U192_shred_user.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U192-BB-06 | Biên | user có submission/teams/answers: P1; answers trong review của user: P1 (biên review answers=0) | user không submission, team, answer, review | shred_user(user) | User bị xóa khỏi DB; không answer nào bị xóa | Đúng như kết quả mong đợi | Pass |
| U192-BB-07 | Cận biên | user có submission/teams/answers: P1; answers trong review của user: P2 (cận biên review answers=1) | user là reviewer cũ (không team), review có 1 answer file | shred_user(user) | Answer bị xóa (skip_log=True) kèm file; Feedback speaker__user xóa; user xóa | Đúng như kết quả mong đợi | Pass |
