# V2-319 · `ReviewTable.submissions_reviewed` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 753–758)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_319_ReviewTable_submissions_reviewed.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.request_user | P1: `None` → trả về `Review.objects.none()`; P2: user chưa có `pk` (`pk=None` hoặc `pk=0`) → trả về `Review.objects.none()`; P3: user có `pk` hợp lệ (`pk > 0`) → trả về `values_list("submission_id", flat=True)` | không có phân hoạch không hợp lệ | `self.request_user.pk`: `0` (biên falsy), `1` (cận biên truthy nhỏ nhất) |
| self.event | P1: đối tượng `Event` hợp lệ | không có phân hoạch không hợp lệ | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-319-BB-01 | self.request_user: P1; self.event: P1 | `self.request_user = None`; `self.event = event` | `table.submissions_reviewed` | Trả về kết quả của `Review.objects.none()`, không gọi `Review.objects.filter` | Đúng như kết quả mong đợi | Pass |
| V2-319-BB-02 | self.request_user: P2; self.event: P1 | `self.request_user = User(pk=None)`; `self.event = event` | `table.submissions_reviewed` | Trả về kết quả của `Review.objects.none()`, không gọi `Review.objects.filter` | Đúng như kết quả mong đợi | Pass |
| V2-319-BB-03 | self.request_user: P3; self.event: P1 | `self.request_user = User(pk=42)`; `self.event = event` | `table.submissions_reviewed` | Gọi `Review.objects.filter(user=request_user, submission__event=event).values_list("submission_id", flat=True)` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
