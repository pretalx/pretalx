# U391 · `recalculate_event_scores` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 47–51)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U391_recalculate_event_scores.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U391-BB-02 | Biên | event.reviews: 0 (P1) | event không có review | event | Không gọi update_review_score; không lỗi | Đúng như kết quả mong đợi | Pass |
| U391-BB-03 | Cận biên | event.reviews: 1 (P2) | 1 review có scores 2+3, score lưu sai = 0 | event | review.score được tính lại và lưu = 5 (theo update_review_score) | Đúng như kết quả mong đợi | Pass |
