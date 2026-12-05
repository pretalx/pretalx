# V2-350 · `SubmissionViewMixin.submission_comment_count` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_350_SubmissionViewMixin_submission_comment_count.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-350-BB-05 | Biên | `self.submission.pk = 0` | `use_submission_comments = True`, `comments.count() = 3` | `submission.pk = 0` | Trả về `None` (không gọi `comments.count()`) | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-06 | Cận biên | `self.submission.pk = 1` | `use_submission_comments = True`, `comments.count() = 3` | `submission.pk = 1` | Trả về `3` | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-07 | Biên | `comments.count() = 0` | `submission.pk = 1`, `use_submission_comments = True` | `comments.count() = 0` | Trả về `0` (không phải `None`) | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-08 | Cận biên | `comments.count() = 1` | `submission.pk = 1`, `use_submission_comments = True` | `comments.count() = 1` | Trả về `1` | Đúng như kết quả mong đợi | Pass |
