# U365 · `SpeakerTable.value_has_arrived` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 285–288)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U365_SpeakerTable_value_has_arrived.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| record.accepted_submission_count | P2: >=1 -> trả record.has_arrived | P1: None hoặc 0 -> None | 0 (min-1), 1 (min), 2 (min+1) |
| record.has_arrived | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U365-BB-01 | record.accepted_submission_count: P2; record.has_arrived: P1 | accepted_submission_count=3, has_arrived=True | value_has_arrived(record) | True | Đúng như kết quả mong đợi | Pass |
| U365-BB-02 | record.accepted_submission_count: P2; record.has_arrived: P2 | accepted_submission_count=3, has_arrived=False | value_has_arrived(record) | False | Đúng như kết quả mong đợi | Pass |
| U365-BB-03 | record.accepted_submission_count: P1 | speaker annotate accepted_submission_count=None, has_arrived=True | value_has_arrived(record) | None | Đúng như kết quả mong đợi | Pass |
