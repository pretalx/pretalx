# V2-395 · `Submission.score_categories` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 626–633)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_395_Submission_score_categories.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.track` | P1: `None` (không thuộc track nào); P2: đối tượng `track` cụ thể | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-395-BB-01 | `self.track`: P1 | `self.event.score_categories.filter(...).order_by("id")` được stub | `track=None` | Gọi `filter(Q(limit_tracks__isnull=True), active=True).order_by("id")` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
| V2-395-BB-02 | `self.track`: P2 | `self.event.score_categories.filter(...).order_by("id")` được stub | `track=track_obj` | Gọi `filter(Q(limit_tracks__isnull=True) \| Q(limit_tracks__in=[track_obj]), active=True).order_by("id")` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
