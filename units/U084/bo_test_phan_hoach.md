# U084 · `ReviewScoreCategoryForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 196–219)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U084_ReviewScoreCategoryForm_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| các value_* trong cleaned_data | P1: giá trị đôi một khác nhau; P2: có None (bỏ qua) | P3: có giá trị trùng | số trường trùng: 1 (không trùng), 2 |
| new_label_ids có label_<id> | P1: có label (được xét); P2: không label (bỏ khỏi kiểm tra trùng) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U084-BB-01 | value_*: P1; label: P1 | category có score cũ id=1,2; new_label_ids=['n1'] | value_1=0, value_2=1, value_n1=2, label_n1='Good' | Không lỗi; trả về cleaned_data | Đúng như kết quả mong đợi | Pass |
| U084-BB-02 | value_*: P2; label: P2 | score cũ 1,2; new_label_ids=['n1'] | value_1=1, value_2=None, value_n1=1, label_n1='' | Không lỗi (value_2 None bị bỏ; value_n1 không label nên không xét trùng) | Đúng như kết quả mong đợi | Pass |
| U084-BB-03 | value_*: P3 | score cũ 1,2 | value_1=1, value_2=1 | Lỗi 'A score cannot be used twice in the same review category.' trên value_1, value_2 và non_field_errors; form.is_valid()=False | Đúng như kết quả mong đợi | Pass |
| U084-BB-04 | value_*: P3; label: P1 | score cũ 1; new_label_ids=['n1'] | value_1=2, value_n1=2, label_n1='Good' | Lỗi trùng trên value_1 và value_n1 | Đúng như kết quả mong đợi | Pass |
