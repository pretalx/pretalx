# U397 · `SubmissionType.default_duration_display` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/type.py` (dòng 87–91)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U397_SubmissionType_default_duration_display.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| default_duration (phút) | P2: >=1 | P1: None/0 -> '' | 0, 1, 59, 60, 61 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U397-BB-01 | default_duration: P2 | - | default_duration=30 | 'Default duration: 30 minutes' (timesince dùng khoảng trắng không ngắt \xa0 giữa số và đơn vị) | Đúng như kết quả mong đợi | Pass |
| U397-BB-02 | default_duration: P1 | - | default_duration=None | '' | Đúng như kết quả mong đợi | Pass |
