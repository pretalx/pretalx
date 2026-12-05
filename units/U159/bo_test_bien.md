# U159 · `daterange_es` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/text/daterange.py` (dòng 37–59)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U159_daterange_es.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U159-BB-05 | Biên | quan hệ date_from / date_to: P1 / Δ=0 | translation.activate('es') | date_from=date_to=2025-05-05 | Trả về '5 de mayo de 2025' | Đúng như kết quả mong đợi | Pass |
| U159-BB-06 | Cận biên | quan hệ date_from / date_to: Δ=1 (P2) | translation.activate('es') | 2025-05-05, 2025-05-06 | Trả về '5 - 6 de mayo de 2025' | Đúng như kết quả mong đợi | Pass |
| U159-BB-07 | Cận biên | quan hệ date_from / date_to: qua tháng 30/04→01/05 (P3) | translation.activate('es') | 2025-04-30, 2025-05-01 | Trả về '30 de abril - 1 de mayo de 2025' | Đúng như kết quả mong đợi | Pass |
| U159-BB-08 | Cận biên | quan hệ date_from / date_to: qua năm 31/12→01/01 (P4) | translation.activate('es') | 2024-12-31, 2025-01-01 | Trả về '' | Đúng như kết quả mong đợi | Pass |
