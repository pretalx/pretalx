# U390 · `talks_for_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 178–185)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U390_talks_for_event.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.current_schedule | P1: có schedule đã release; P2: None (chưa release) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U390-BB-01 | event.current_schedule: P1 | schedule v1 có slot cho S1 (có giờ), S2 không có slot | event | Trả về [S1] kèm speakers đã sắp xếp (with_sorted_speakers) | Đúng như kết quả mong đợi | Pass |
| U390-BB-02 | event.current_schedule: P2 | event chưa release schedule | event | Trả về queryset rỗng (event.submissions.none()) | Đúng như kết quả mong đợi | Pass |
