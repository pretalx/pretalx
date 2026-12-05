# U254 · `set_pending_state` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 407–419)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U254_set_pending_state.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| new_state so với submission.state | P1: khác state hiện tại; P2: None | P3: bằng state hiện tại | không có biên số – chỉ phân hoạch |
| Input [submission, new_state] → previous pending_state / new_state thuộc accepted_states | P1: một trong hai thuộc accepted/confirmed; P2: không cái nào | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U254-BB-01 | new_state: P1; accepted_states: P1 | state=submitted, pending_state=None | new_state='accepted' | pending_state='accepted' được lưu (update_fields=['pending_state']); update_talk_slots gọi -> slot wip được tạo | Đúng như kết quả mong đợi | Pass |
| U254-BB-02 | new_state: P2; accepted_states: P2 | state=submitted, pending_state=None | new_state=None | Lưu pending_state=None; không gọi update_talk_slots | Đúng như kết quả mong đợi | Pass |
| U254-BB-03 | new_state: P3 | state=submitted | new_state='submitted' | Raise SubmissionError("A proposal's pending state cannot be the same as its current state."); DB không đổi | Đúng như kết quả mong đợi | Pass |
