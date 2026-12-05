# U367 · `ReviewTable._raw_score` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 506–507)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U367_ReviewTable__raw_score.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U367-BB-04 | Biên | value: 0 | - | _raw_score(0.00) | Decimal('0.0') | Đúng như kết quả mong đợi | Pass |
| U367-BB-05 | Biên | value: 2.25 | - | _raw_score(2.25) | Decimal('2.2') do định dạng float làm tròn nửa chẵn [NGHI LỖI: có thể kỳ vọng 2.3 (làm tròn nửa lên)] | Đúng như kết quả mong đợi | Pass |
| U367-BB-06 | Cận biên | value: 2.24 (cận biên dưới, bước -0.01) | - | _raw_score(2.24) | Decimal('2.2') | Đúng như kết quả mong đợi | Pass |
| U367-BB-07 | Cận biên | value: 2.26 (cận biên trên, bước +0.01) | - | _raw_score(2.26) | Decimal('2.3') | Đúng như kết quả mong đợi | Pass |
