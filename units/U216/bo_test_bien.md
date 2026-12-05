# U216 · `ReviewSubmission.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/review.py` (dòng 693–706)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U216_ReviewSubmission_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U216-BB-07 | Biên | review_submit: A2; ignored_reviews: I1 / 0 phần tử (min) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=skip_for_now trên ABC, session trống | session['conf_ignored_reviews']=[10]; 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
| U216-BB-08 | Cận biên | review_submit: A2; ignored_reviews: I2 / 1 phần tử (min+1) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[11]; thêm GHI (pk=12) chưa review | POST skip_for_now trên ABC | Danh sách gồm [11, 10]; 302 tới GHI.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
