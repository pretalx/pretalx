# U236 · `times` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/times.py` (dòng 11–20)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U236_times.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U236-BB-03 | Biên | text: P1 / 1 | - | text=1; text='1' | Trả về 'once' cho cả hai | Đúng như kết quả mong đợi | Pass |
| U236-BB-04 | Biên | text: P2 / 2 | - | text=2 | Trả về 'twice' | Đúng như kết quả mong đợi | Pass |
| U236-BB-05 | Cận biên | text: P3 / 0 | - | text=0 | Trả về '0 times' | Đúng như kết quả mong đợi | Pass |
| U236-BB-06 | Cận biên | text: P3 / 3 | - | text=3 | Trả về '3 times' | Đúng như kết quả mong đợi | Pass |
