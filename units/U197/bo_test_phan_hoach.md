# U197 · `SubmissionOrgaForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 474–499)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U197_SubmissionOrgaForm_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → start | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |
| Input [self] → end so với start | P1: None; P2: end >= start | P3: end < start | start=10:00: end=09:59:59, 10:00:00, 10:00:01 |
| Input [self] → room | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U197-BB-01 | start: P1; end: P1; room: P1 | - | start=None, end=None, room=None | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U197-BB-02 | start: P2; end: P2; room: P2 | - | start=10:00, end=10:30, room=R1 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U197-BB-03 | start: P2; end: P1; room: P2 | - | start=10:00, end=None, room=R1 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U197-BB-04 | start: P1; room: P2 | - | room=R1, start=None | Lỗi trên 'room': 'You cannot assign a room without setting the start time as well.' | Đúng như kết quả mong đợi | Pass |
| U197-BB-05 | start: P2; room: P1 | - | start=10:00, room=None | Lỗi trên 'start': 'You cannot set a start time without assigning the room as well.' | Đúng như kết quả mong đợi | Pass |
| U197-BB-06 | end: P3 | - | start=10:00, end=09:00, room=R1 | Lỗi trên 'end': 'The end time has to be after the start time.' | Đúng như kết quả mong đợi | Pass |
