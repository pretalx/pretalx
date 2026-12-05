# U372 · `EventReviewSettings.scores_formset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/event.py` (dòng 423–439)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U372_EventReviewSettings_scores_formset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.method | P1: 'POST' -> formset bound với request.POST; P2: khác (GET) -> unbound | - | không có biên số – chỉ phân hoạch |
| ReviewScoreCategory theo event | P1: category của event hiện tại; P2: category của event khác -> loại | - | số category: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U372-BB-01 | request.method: P2; ReviewScoreCategory theo event: P1 | event demo có 2 category, không event khác có category | GET trang review settings | formset.is_bound False; prefix 'scores'; len(formset.forms)==2 (extra=0); can_delete True | Đúng như kết quả mong đợi | Pass |
| U372-BB-02 | request.method: P1; ReviewScoreCategory theo event: P2 | event demo có 1 category c1; event khác có 1 category c9 | POST scores-TOTAL_FORMS=1, scores-INITIAL_FORMS=1, ... | formset.is_bound True; formset.data là request.POST; queryset chỉ chứa c1, không chứa c9 | Đúng như kết quả mong đợi | Pass |
