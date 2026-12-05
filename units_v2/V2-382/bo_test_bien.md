# V2-382 · `delete_review` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 24–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_382_delete_review.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-382-BB-03 | Biên | `len(review.answers.all()) = 0` (biên dưới vòng lặp) | `transaction.atomic` được stub | `answers=[]` | 0 lần gọi `answer.delete`, 1 lần gọi `review.delete` | Đúng như kết quả mong đợi | Pass |
| V2-382-BB-04 | Cận biên | `len(review.answers.all()) = 1` (min + 1) | `transaction.atomic` được stub | `answers=[a1]` | 1 lần gọi `a1.delete(skip_log=True)`, sau đó gọi `review.delete` | Đúng như kết quả mong đợi | Pass |
| V2-382-BB-05 | Cận biên | `len(review.answers.all()) = 2` (min + 2) | `transaction.atomic` được stub | `answers=[a1, a2]` | 2 lần gọi `delete(skip_log=True)` cho `a1`, `a2`, sau đó gọi `review.delete` | Đúng như kết quả mong đợi | Pass |
