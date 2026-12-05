# U391 · `recalculate_event_scores` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 47–51)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U391_recalculate_event_scores.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.reviews | P1: rỗng; P2: >=1 review | - | số review: 0, 1, nhiều |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U391-BB-01 | event.reviews: P2 | 3 review ở 2 submission | event | update_review_score gọi đúng 3 lần; reviews của event khác không bị đổi | Đúng như kết quả mong đợi | Pass |
