# U351 · `TrustedPlainMailTextPlaceholder.render` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 165–166)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U351_TrustedPlainMailTextPlaceholder_render.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U351-BB-04 | Biên | _args: 0 | ph với args=[], func=lambda: 'x' | render({}) | 'x' | Đúng như kết quả mong đợi | Pass |
| U351-BB-05 | Cận biên | _args: 1 | ph args=['event'], func=lambda event: 'y' | render({'event':E}) | 'y' | Đúng như kết quả mong đợi | Pass |
