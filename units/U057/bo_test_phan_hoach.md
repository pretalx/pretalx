# U057 · `_handle_submission_move` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 246–286)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U057_handle_submission_move.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| old_slots & new_slots (chênh lệch số slot hợp lệ) | P1: >0 (canceled); P2: =0 (chỉ moved); P3: <0 (new) |  | diff: -2, -1, 0, 1, 2 |
| chữ ký (room_id, start) trùng giữa cũ/mới | P1: trùng (bị loại khỏi so sánh); P2: khác |  | không có biên số – chỉ phân hoạch |
| slot của submission khác trong old/new_slots | P1: bị bỏ qua |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U057-BB-01 | diff: P1; sig: P2; other: P1 | old [(R1,9),(R1,11),(R1,13)], new [(R2,15)] của S; old/new có thêm slot của submission T | _handle_submission_move(S, old, new) | canceled = 2 slot cũ đầu danh sách; moved 1 (slot cũ thứ 3 → R2 15:00); slot của T không xuất hiện | Đúng như kết quả mong đợi | Pass |
| U057-BB-02 | diff: P3; sig: P2 | old [(R1,9)], new [(R2,10),(R2,12),(R2,14)] | _handle_submission_move(S, old, new) | new = 2 slot mới đầu; moved 1 | Đúng như kết quả mong đợi | Pass |
| U057-BB-03 | diff: P2; sig: P1 | old/new đều [(R1,10:00)] | _handle_submission_move(S, old, new) | ([], [], []) | Đúng như kết quả mong đợi | Pass |
