# U084 · `ReviewScoreCategoryForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 196–219)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U084_ReviewScoreCategoryForm_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U084-BB-05 | Biên | value_*: số trường trùng = 2 (P3) | score cũ 1,2 | value_1=2, value_2=2 | Lỗi 'A score cannot be used twice in the same review category.' trên value_1, value_2 và non-field; is_valid()=False | Đúng như kết quả mong đợi | Pass |
| U084-BB-06 | Cận biên | value_*: số trường trùng = 1 (P1) | score 1,2 | value_1=1, value_2=2 | Không lỗi | Đúng như kết quả mong đợi | Pass |
