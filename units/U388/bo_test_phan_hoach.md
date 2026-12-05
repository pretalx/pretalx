# U388 · `TalkSlot.event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 157–158)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U388_TalkSlot_event.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.submission | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| self.schedule | P1: có | P2: None (khi cũng không có submission) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U388-BB-01 | submission: P1; schedule: P1 | Slot có submission thuộc event E, schedule của E | slot.event | E | Đúng như kết quả mong đợi | Pass |
| U388-BB-02 | submission: P2 | Break (submission=None) thuộc schedule của event F | slot.event | F | Đúng như kết quả mong đợi | Pass |
| U388-BB-03 | schedule: P2 | Slot chưa lưu, submission=None, schedule=None | slot.event | Ném RelatedObjectDoesNotExist/AttributeError | Đúng như kết quả mong đợi | Pass |
