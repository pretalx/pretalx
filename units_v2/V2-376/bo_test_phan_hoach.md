# U387 · `Schedule.previous_schedule` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/schedule.py` (dòng 114–118)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U387_Schedule_previous_schedule.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.published | P1: None (WIP); P2: có thời điểm |  | published của bản khác: self-1s, =self, self+1s |
| các schedule khác của event | P1: có bản publish trước; P2: không có |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U387-BB-01 | published: P1; others: P1 | v1 (t1), v2 (t2>t1), WIP | wip.previous_schedule | v2 | Đúng như kết quả mong đợi | Pass |
| U387-BB-02 | published: P2; others: P2 | v1 là bản đầu tiên (chỉ có thêm WIP) | v1.previous_schedule | None | Đúng như kết quả mong đợi | Pass |
