# V2-063 · `CfPForm.clean_count_length_in` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/cfp.py` (dòng 103–128)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_063_CfPForm_clean_count_length_in.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-063-BB-08 | Cận biên | max_length - 1 = 199 (hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 199}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-09 | Biên | max_length = 200 (đúng bằng giới hạn, hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 200}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-10 | Cận biên | max_length + 1 = 201 (vượt giới hạn 1 đơn vị) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 201}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-11 | Biên | min_length = 200 (đúng bằng giới hạn, hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 200, 'max_length': None}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-12 | Cận biên | min_length = 201 (vượt giới hạn 1 đơn vị) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 201, 'max_length': None}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | Pass |
