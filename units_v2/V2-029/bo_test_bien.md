# V2-029 · `i18n_string` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/utils.py` (dòng 43–67)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_029_i18n_string.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-029-BB-06 | Biên | `len(locales) = 0` (min) | — | `i18n_string("Hi", [])` | `LazyI18nString({"en": "Hi"})` | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-07 | Cận biên | `len(locales) = 1` (min+1) | — | `i18n_string("Hi", ["de"])` | `LazyI18nString` có `"en": "Hi"` và `"de"` được dịch | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-08 | Biên | `len(data) = 0` (`""`) | — | `i18n_string("", ["de"])` | `LazyI18nString` có `"en": ""` và `"de"` từ `gettext("")` | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-09 | Cận biên | `len(data) = 1` (`"a"`) | — | `i18n_string("a", ["de"])` | `LazyI18nString` có `"en": "a"` và `"de"` từ `gettext("a")` | Đúng như kết quả mong đợi | Pass |
