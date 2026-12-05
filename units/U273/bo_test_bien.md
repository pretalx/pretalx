# U273 · `_score_prefix` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/receivers.py` (dòng 29–33)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U273_score_prefix.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U273-BB-04 | Biên | name: độ dài 6 'score_' | - | name='score_' | Trả về 'score_' | Đúng như kết quả mong đợi | Pass |
| U273-BB-05 | Cận biên | name: độ dài 5 'score' | - | name='score' | Trả về None | Đúng như kết quả mong đợi | Pass |
| U273-BB-06 | Cận biên | name: độ dài 7 'score_1' | - | name='score_1' | Trả về 'score_' | Đúng như kết quả mong đợi | Pass |
