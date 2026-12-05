# U237 · `detect_markdown` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/text/diff.py` (dòng 32–36)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U237_detect_markdown.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U237-BB-06 | Biên | text: 6 dấu # (P1) | - | text='###### H' | Trả về True | Đúng như kết quả mong đợi | Pass |
| U237-BB-07 | Cận biên | text: 7 dấu # (P2) | - | text='####### H' | Trả về False | Đúng như kết quả mong đợi | Pass |
