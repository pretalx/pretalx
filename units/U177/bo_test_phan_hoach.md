# U177 · `validate_slot_within_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/validators/slot.py` (dòng 8–14)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U177_validate_slot_within_event.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: None/falsy; P2: trong [datetime_from, datetime_to] | P3: < datetime_from; P4: > datetime_to | datetime_from (00:00:00 ngày đầu) -1s, =, +1s; datetime_to (23:59:59 ngày cuối) -1s, =, +1s |
| event | P1: có | P2: None | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U177-BB-01 | value: P2; event: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=2026-06-11 12:00+02:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U177-BB-02 | value: P1; event: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | value=None | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U177-BB-03 | event: P2 |  | value=2000-01-01 00:00, event=None | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
