# U371 · `AccessCodeView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 766–774)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U371_AccessCodeView_get_context_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U371-BB-04 | Biên | số submission: 0 | AC chưa được dùng | GET chi tiết AC (action update) | context['submissions'] rỗng | Đúng như kết quả mong đợi | Pass |
| U371-BB-05 | Cận biên | số submission: 1 | AC dùng bởi đúng S1 (submitted) | GET chi tiết AC (action update) | context['submissions'] chỉ chứa S1 | Đúng như kết quả mong đợi | Pass |
