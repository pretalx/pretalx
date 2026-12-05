# U125 · `ReviewScoreCategoryForm.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 221–239)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U125_ReviewScoreCategoryForm_save.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U125-BB-04 | Biên | value score cũ: 0 (P1) | S1 value=1 | value_1=0, label_1='zero' | S1 value=0 (không bị xóa vì 0 khác None/'') | Đúng như kết quả mong đợi | Pass |
| U125-BB-05 | Biên | score mới: value=0 (P1) | new_label_ids=['n1'] | value_n1=0, label_n1='zero' | Tạo score value=0 | Đúng như kết quả mong đợi | Pass |
| U125-BB-06 | Cận biên | value score cũ: 1 (P1) | S1 value=2 | value_1=1, label_1='one' | S1 value=1, label='one' (không bị xóa) | Đúng như kết quả mong đợi | Pass |
