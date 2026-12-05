# U017 · `render_diff` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/text/diff.py` (dòng 88–155)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U017_render_diff.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U017-BB-08 | Biên | threshold: len = threshold (P2) | - | render_diff('a'*10, 'b'*9, threshold=10) | is_diff True | Đúng như kết quả mong đợi | Pass |
| U017-BB-09 | Cận biên | threshold: len = threshold-1 | - | render_diff('a'*9, 'b'*9, threshold=10) | Trả về {'is_diff': False} | Đúng như kết quả mong đợi | Pass |
| U017-BB-10 | Cận biên | threshold: len = threshold+1 | - | render_diff('a'*11, 'b'*11, threshold=10) | is_diff True | Đúng như kết quả mong đợi | Pass |
