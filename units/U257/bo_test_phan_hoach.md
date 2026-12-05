# U257 · `version_prefix` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/widget.py` (dòng 65–71)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U257_version_prefix.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| version | P1: None/''; P2: chuỗi khác rỗng | - | không có biên số – chỉ phân hoạch |
| event.current_schedule | P1: có (version 'v1'); P2: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U257-BB-01 | version: P1; event.current_schedule: P1 | event current_schedule.version='v1' | version=None | Trả về 'v1' | Đúng như kết quả mong đợi | Pass |
| U257-BB-02 | version: P2; event.current_schedule: P2 | event chưa release schedule (current_schedule None) | version='v0' | Trả về 'v0' | Đúng như kết quả mong đợi | Pass |
