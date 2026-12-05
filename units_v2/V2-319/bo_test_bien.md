# V2-319 · `ReviewTable.submissions_reviewed` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 753–758)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_319_ReviewTable_submissions_reviewed.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-319-BB-04 | Biên | `self.request_user.pk = 0` (biên falsy) | `self.request_user = User(pk=0)`; `self.event = event` | `table.submissions_reviewed` | Trả về `Review.objects.none()`, không gọi `Review.objects.filter` | Đúng như kết quả mong đợi | Pass |
| V2-319-BB-05 | Cận biên | `self.request_user.pk = 1` (biên+1, truthy nhỏ nhất) | `self.request_user = User(pk=1)`; `self.event = event` | `table.submissions_reviewed` | Gọi `Review.objects.filter(user=request_user, submission__event=event).values_list("submission_id", flat=True)` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
