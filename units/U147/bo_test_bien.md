# U147 · `get_option_count_help_text` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 11–28)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U147_get_option_count_help_text.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U147-BB-05 | Biên | max_number: =min (P2) | - | text='', min=2, max=2 | 'Please select exactly 2 options.' | Đúng như kết quả mong đợi | Pass |
| U147-BB-06 | Cận biên | max_number: min+1 (P2) | - | text='Pick', min=2, max=3 | 'Pick Please select between 2 and 3 options.' | Đúng như kết quả mong đợi | Pass |
| U147-BB-07 | Cận biên | max_number: min-1 (P2) | - | text='', min=3, max=2 | 'Please select between 3 and 2 options.' [NGHI LỖI: không kiểm tra min>max] | XFAIL (NGHI LỖI: không kiểm tra min>max) | XFAIL |
