# U395 · `_locale_choices` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 406–411)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U395_locale_choices.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U395-BB-03 | Biên | số submission: count=0 (P1) | locales en,de; chỉ submission en | bound | Choice 'de' có count=0 | Đúng như kết quả mong đợi | Pass |
| U395-BB-04 | Cận biên | số submission: count=1 (P2) | locales en,de; 1 submission content_locale=de | bound | Choice 'de' có count=1; 'en' count=0 | Đúng như kết quả mong đợi | Pass |
