# U064 · `QuestionView.form_valid` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 415–462)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U064_QuestionView_form_valid.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U064-BB-06 | Biên | changed: 1 | variant 'choices'; formset có 1 form option mới đã điền | POST kèm file options | messages.error 'You cannot change the options and upload an option file at the same time.'; form_invalid (200); không lưu | Đúng như kết quả mong đợi | Pass |
| U064-BB-07 | Cận biên | changed: 0 (chỉ form mới đánh DELETE) | variant 'multiple_choice'; formset chỉ có form mới đã điền nhưng đánh DELETE | POST kèm file options | Không lỗi; câu hỏi lưu; save_related_formset không được gọi | Đúng như kết quả mong đợi | Pass |
