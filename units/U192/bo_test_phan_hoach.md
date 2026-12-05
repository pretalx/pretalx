# U192 · `shred_user` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/user.py` (dòng 105–131)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U192_shred_user.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| user có submission/teams/answers | P1: không có gì | P2: có submission; P3: thuộc team; P4: có answer speaker; P5: có answer qua submission | không có biên số – chỉ phân hoạch |
| answers trong review của user | P1: 0; P2: >=1 | - | 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U192-BB-01 | user có submission/teams/answers: P1; answers trong review của user: P2 | user không submission, team, answer speaker; là reviewer cũ có 2 review answer (file) | shred_user(user) | Các answer review bị xóa từng cái (skip_log=True) kèm file; log của user xóa; actions_by(user).person=None; Feedback speaker__user xóa; delete_user_signal gửi với db_delete=True; user bị xóa khỏi DB | Đúng như kết quả mong đợi | Pass |
| U192-BB-02 | user có submission/teams/answers: P2 | user là speaker 1 submission | shred_user(user) | UserDeletionError 'Cannot delete user <email> because they have submissions, answers, or teams. Please deactivate this user instead.'; user vẫn tồn tại | Đúng như kết quả mong đợi | Pass |
| U192-BB-03 | user có submission/teams/answers: P3 | user thuộc 1 team | shred_user(user) | UserDeletionError; user vẫn tồn tại | Đúng như kết quả mong đợi | Pass |
| U192-BB-04 | user có submission/teams/answers: P4 | user có Answer speaker__user | shred_user(user) | UserDeletionError; user vẫn tồn tại | Đúng như kết quả mong đợi | Pass |
| U192-BB-05 | user có submission/teams/answers: P5 | Answer gắn submission có speaker là user | shred_user(user) | UserDeletionError; user vẫn tồn tại | Đúng như kết quả mong đợi | Pass |
