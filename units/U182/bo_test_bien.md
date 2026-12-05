# U182 · `RequestRequire.get_help_text` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/forms.py` (dòng 161–181)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U182_RequestRequire_get_help_text.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U182-BB-05 | Biên | min_length: P1; max_length: P1 (biên min=0, max=0) | - | get_help_text('', 0, 0) | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U182-BB-06 | Cận biên | min_length: P2; max_length: P1 (cận biên min=1) | - | get_help_text('', 1, None, 'chars') | 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | Pass |
| U182-BB-07 | Cận biên | max_length: P2 (cận biên max=1) | - | get_help_text('', None, 1, 'chars') | 'Please write at most 1 characters.' | Đúng như kết quả mong đợi | Pass |
