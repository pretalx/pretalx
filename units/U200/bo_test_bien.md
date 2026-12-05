# U200 · `validate_option_count` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 31–38)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U200_validate_option_count.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U200-BB-05 | Biên | value (count): =min (P1) | - | value=['a','b'], min=2, max=4 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U200-BB-06 | Biên | value (count): =max (P1) | - | value=['a','b','c','d'], min=2, max=4 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U200-BB-07 | Cận biên | value (count): min-1 (P2) | - | value=['a'], min=2, max=4 | ValidationError 'Please select between 2 and 4 options. You selected 1 options.' | Đúng như kết quả mong đợi | Pass |
| U200-BB-08 | Cận biên | value (count): max+1 (P3) | - | value=['a','b','c','d','e'], min=2, max=4 | ValidationError '... You selected 5 options.' | Đúng như kết quả mong đợi | Pass |
