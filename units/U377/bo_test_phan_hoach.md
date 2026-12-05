# U377 · `BulkReview._build_row` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 300–308)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U377_BulkReview__build_row.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.categories (số score category active) | C1: 0; C2: >=1 | - | số phần tử: 0, 1, 2 |
| category có áp dụng cho submission (track) không | A1: có trong form (field score_<id>); A2: không có trong form | - | không có biên số – chỉ phân hoạch |
| state | S1: mặc định 'initial'; S2: 'saved'; S3: 'error' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U377-BB-01 | self.categories: C2; category áp dụng: A1; state: S1 | BulkReview với event E; submission S (track T1); form = ReviewForm đã dựng cho S; 1 category C1 active áp dụng cho S | _build_row(S, form) | {'submission': S, 'form': form, 'score_fields': [form['score_<C1.id>']], 'state': 'initial'} | Đúng như kết quả mong đợi | Pass |
| U377-BB-02 | self.categories: C2; category áp dụng: A2; state: S2 | BulkReview với event E; submission S (track T1); form = ReviewForm dựng cho S với categories=[C1] (chỉ C1 áp dụng cho T1); 2 category active: C1 (mọi track), C2 giới hạn track T2 | _build_row(S, form, state='saved') | score_fields == [field C1, None] (get_score_field trả None khi không có field); state == 'saved' | Đúng như kết quả mong đợi | Pass |
| U377-BB-03 | self.categories: C1; state: S3 | BulkReview với event E; submission S (track T1); form = ReviewForm đã dựng cho S; E không có score category active | _build_row(S, form, state='error') | {'submission': S, 'form': form, 'score_fields': [], 'state': 'error'} | Đúng như kết quả mong đợi | Pass |
