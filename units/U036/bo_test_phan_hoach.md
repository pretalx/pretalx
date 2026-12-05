# U036 · `ReviewTable._load_all_scores` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 770–817)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U036_ReviewTable__load_all_scores.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số submission trong rows | P1: >=1; P2: 0 -> cache {} và return sớm | - | 0, 1, nhiều |
| can_see_all_reviews | P1: True -> tổng hợp mọi review; P2: False -> chỉ review của request_user | - | không có biên số – chỉ phân hoạch |
| aggregate_method | P1: 'median' -> statistics.median; P2: khác -> statistics.fmean | - | không có biên số – chỉ phân hoạch |
| score.category_id | P1: thuộc independent_categories; P2: không thuộc -> bỏ qua | - | không có biên số – chỉ phân hoạch |
| số giá trị score/category | P1: 1 giá trị; P2: nhiều (chẵn/lẻ) | - | 1, 2, 3 giá trị; làm tròn 1 chữ số quanh x.x5 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U036-BB-01 | số submission trong rows: P1; can_see_all_reviews: P1; aggregate_method: P2; score.category_id: P1; số giá trị score/category: P2 | rows có S1; can_see_all_reviews=True, aggregate_method='mean'; independent_categories=[c1]; S1 có 3 review c1 giá trị 1,2,4 | _load_all_scores() | _scores_cache == {S1.pk: {c1.pk: 2.3}} (fmean 2.333 làm tròn 1 chữ số) | Đúng như kết quả mong đợi | Pass |
| U036-BB-02 | aggregate_method: P1; score.category_id: P2; số giá trị score/category: P1 | rows có S1; can_see_all_reviews=True, aggregate_method='median'; independent_categories=[c1]; S1 có 1 review: c1=3, c3 (không độc lập)=5 | _load_all_scores() | _scores_cache == {S1.pk: {c1.pk: 3}} (c3 bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
| U036-BB-03 | can_see_all_reviews: P2 | rows có S1; can_see_all_reviews=False; request_user u có review S1 c1=3, c3=5; user khác review S1 c1=1 | _load_all_scores() | _scores_cache == {S1.pk: {c1.pk: 3}} | Đúng như kết quả mong đợi | Pass |
| U036-BB-04 | số submission trong rows: P2 | bảng không có dòng | _load_all_scores() | self._scores_cache == {}; không truy vấn Review | Đúng như kết quả mong đợi | Pass |
