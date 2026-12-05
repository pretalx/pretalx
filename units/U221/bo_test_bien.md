# U221 · `ReviewForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 328–345)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U221_ReviewForm_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U221-BB-05 | Biên | số điểm được chọn: 0 (P2) | score_mandatory=True | score_C1='', score_C2='-' | non_field error 'Please provide at least one review score!'; cleaned_data['score_C2']='' | Đúng như kết quả mong đợi | Pass |
| U221-BB-06 | Cận biên | số điểm được chọn: 1 (P1) | score_mandatory=True | score_C1=<score 2>, score_C2='' | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U221-BB-07 | Cận biên | số điểm được chọn: 2 (P1) | score_mandatory=True | C1=score1, C2=score2 | Không lỗi | Đúng như kết quả mong đợi | Pass |
