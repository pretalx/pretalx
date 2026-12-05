# U187 · `validate_key` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/text/css.py` (dòng 112–130)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U187_validate_key.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U187-BB-07 | Biên | từng giá trị trong style[key] (tách bởi ' '): 4 chữ số (max, P2) | style={'padding':'9999px'} | validate_key(key='padding', style=style) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U187-BB-08 | Cận biên | từng giá trị trong style[key] (tách bởi ' '): 5 chữ số (max+1, P3) | style={'padding':'10000px'} | validate_key(key='padding', style=style) | ValidationError '“10000px” is not allowed as attribute of “padding”' | Đúng như kết quả mong đợi | Pass |
