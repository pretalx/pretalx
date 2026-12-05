# U310 · `validate_speakers_within_limit` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/validators/speaker.py` (dòng 11–35)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U310_validate_speakers_within_limit.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.cfp.max_speakers | P1: None (dùng DEFAULT_MAX_SPEAKERS=50); P2: số nguyên | - | không có biên số – chỉ phân hoạch |
| tổng current+pending+additional | P1: <= max | P2: > max | max=3: 2, 3, 4; max=None(50): 49, 50, 51 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U310-BB-01 | max_speakers: P2; tổng: P1 | cfp.max_speakers=3 | current=1, pending=0, additional=1 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U310-BB-02 | max_speakers: P1; tổng: P1 | cfp.max_speakers=None (DEFAULT_MAX_SPEAKERS=50) | current=1, pending=0, additional=10 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U310-BB-03 | tổng: P2 | cfp.max_speakers=3 | current=3, pending=1, additional=1 | ValidationError 'This would exceed the maximum of 3 speakers per proposal. Currently: 3 speaker(s) and 1 pending invitation(s).' | Đúng như kết quả mong đợi | Pass |
| U310-BB-04 | tổng: P2 (additional=0) | max_speakers=1, current=2 | current=2, pending=0, additional=0 | ValidationError (2>1) dù không thêm ai [NGHI LỖI: chặn cả khi additional=0 nếu đã vượt giới hạn] | XFAIL (NGHI LỖI: chặn cả khi additional=0 nếu đã vượt giới hạn) | XFAIL |
