# U377 · `BulkReview._build_row` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/review.py` (dòng 300–308)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U377_BulkReview__build_row.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U377-BB-04 | Biên | categories: 0 (min) | BulkReview với event E; submission S; form = ReviewForm đã dựng cho S; E không có score category active | _build_row(S, form) | {'submission': S, 'form': form, 'score_fields': [], 'state': 'initial'} | Đúng như kết quả mong đợi | Pass |
| U377-BB-05 | Cận biên | categories: 1 (min+1) | BulkReview với event E; submission S; form = ReviewForm đã dựng cho S; 1 category C1 active | _build_row(S, form) | score_fields == [form['score_<C1.id>']] (len 1); state 'initial' | Đúng như kết quả mong đợi | Pass |
| U377-BB-06 | Cận biên | categories: 2 (min+2) | BulkReview với event E; submission S; form = ReviewForm đã dựng cho S; 2 category C1, C2 active áp dụng cho S | _build_row(S, form) | score_fields len 2 theo đúng thứ tự self.categories | Đúng như kết quả mong đợi | Pass |
