# U392 · `propagate_default_duration` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/submission_type.py` (dòng 9–13)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U392_propagate_default_duration.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| submission.duration của submissions thuộc type | P1: null (dùng mặc định); P2: có giá trị riêng | - | số submission null: 0, 1, nhiều |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U392-BB-01 | submission.duration: P1 | ST default_duration=60; S1 duration=None, có slot wip start=10:00 end=10:30 | submission_type=ST | update_duration(S1) -> slot S1 end=11:00 | Đúng như kết quả mong đợi | Pass |
| U392-BB-02 | submission.duration: P2 | ST default_duration=60; S2 duration=20 có slot wip start=10:00 end=10:20 | submission_type=ST | Không gọi update_duration; slot S2 giữ 10:00-10:20 | Đúng như kết quả mong đợi | Pass |
