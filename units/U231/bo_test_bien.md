# U231 · `settings_keys` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/log.py` (dòng 96–106)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U231_settings_keys.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U231-BB-04 | Biên | số form: P1 / số form 0 | - | settings_keys() | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U231-BB-05 | Cận biên | số form: P2 / số form 1 | FormA.Meta.json_fields={'heading_font':'display_settings'} | settings_keys(FormA) | Trả về ['display_settings.heading_font'] | Đúng như kết quả mong đợi | Pass |
| U231-BB-06 | Cận biên | số form: P2 / số form 2 | FormA json {'a':'p'} + hierarkey ('b',); FormB hierarkey ('c',) | settings_keys(FormA, FormB) | Trả về ['p.a','settings.b','settings.c'] (json trước hierarkey, theo thứ tự form) | Đúng như kết quả mong đợi | Pass |
