# U221 · `ReviewForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 328–345)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U221_ReviewForm_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| score_<category> của từng category | P1: giá trị điểm; P2: '' / None; P3: '-' (chuyển thành '') | - | không có biên số – chỉ phân hoạch |
| review_settings['score_mandatory'] | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| số điểm được chọn | P1: >=1 | P2: 0 (khi mandatory) | số điểm: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U221-BB-01 | score_<category>: P1; score_mandatory: P2; số điểm được chọn: P1 | 1 category C1; score_mandatory=True | score_C1=<score 2> | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U221-BB-02 | score_<category>: P2; score_mandatory: P1 | 2 category C1,C2; score_mandatory=False | score_C1='', score_C2=None | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U221-BB-03 | score_<category>: P3; score_mandatory: P1 | score_mandatory=False | score_C1='-' | cleaned_data['score_C1']=''; không lỗi | Đúng như kết quả mong đợi | Pass |
| U221-BB-04 | số điểm được chọn: P2 | 2 category C1,C2; score_mandatory=True | score_C1='', score_C2=None | non_field error 'Please provide at least one review score!' | Đúng như kết quả mong đợi | Pass |
