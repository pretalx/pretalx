# U155 · `ChoiceFilter._grouped_choices` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 311–321)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U155_ChoiceFilter__grouped_choices.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U155-BB-04 | Biên | self.choices: P1 – 0 choice | ChoiceFilter(choices=[]) | table_filter._grouped_choices() | [] | Đúng như kết quả mong đợi | Pass |
| U155-BB-05 | Cận biên | choices: 1, group:P1 | choices=[('a','A')] | table_filter._grouped_choices() | [('a','A')] | Đúng như kết quả mong đợi | Pass |
