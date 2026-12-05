# U256 · `_build_datetime` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 193–210)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U256_build_datetime.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U256-BB-07 | Biên | giá trị nhập: =min (P1) | min=2026-01-01T10:00Z | field.clean('2026-01-01T10:00:00Z') | Hợp lệ | Đúng như kết quả mong đợi | Pass |
| U256-BB-08 | Biên | giá trị nhập: =max (P1) | max=2026-01-31T18:00Z | field.clean('2026-01-31T18:00:00Z') | Hợp lệ | Đúng như kết quả mong đợi | Pass |
| U256-BB-09 | Cận biên | giá trị nhập: min-1s (P2) | min=2026-01-01T10:00Z | field.clean('2026-01-01T09:59:59Z') | ValidationError từ MinDateTimeValidator | Đúng như kết quả mong đợi | Pass |
| U256-BB-10 | Cận biên | giá trị nhập: min+1s (P1) | min=2026-01-01T10:00Z | field.clean('2026-01-01T10:00:01Z') | Hợp lệ | Đúng như kết quả mong đợi | Pass |
| U256-BB-11 | Cận biên | giá trị nhập: max-1s (P1) | max=2026-01-31T18:00Z | field.clean('2026-01-31T17:59:59Z') | Hợp lệ | Đúng như kết quả mong đợi | Pass |
| U256-BB-12 | Cận biên | giá trị nhập: max+1s (P3) | max=2026-01-31T18:00Z | field.clean('2026-01-31T18:00:01Z') | ValidationError từ MaxDateTimeValidator | Đúng như kết quả mong đợi | Pass |
