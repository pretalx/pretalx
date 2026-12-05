# V2-390 · `SubmissionQuerySet.with_current_slots` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 67–76)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_390_SubmissionQuerySet_with_current_slots.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event.current_schedule` | P1: `None` (sự kiện chưa có lịch hiện tại); P2: đối tượng schedule hợp lệ có `talks.select_related("room")` | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-390-BB-01 | `event.current_schedule`: P1 | `qs` là QuerySet giả có `prefetch_related` | `with_current_slots(qs, event(current_schedule=None))` | Trả về chính `qs`, không gọi `prefetch_related` | Đúng như kết quả mong đợi | Pass |
| V2-390-BB-02 | `event.current_schedule`: P2 | `event.current_schedule.talks.select_related("room")` trả về `talks_qs`; `models.Prefetch` được stub | `with_current_slots(qs, event)` | Gọi `talks.select_related("room")`, tạo `Prefetch("slots", queryset=talks_qs, to_attr="_prefetched_current_slots")`, gọi và trả về `qs.prefetch_related(...)` | Đúng như kết quả mong đợi | Pass |
