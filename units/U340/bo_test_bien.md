# U340 · `title_segment` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/page_title.py` (dòng 10–13)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U340_title_segment.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U340-BB-06 | Biên | value (sau strip, bỏ hậu tố '::'): độ dài sau xử lý 0 | - | value='' ; value='   ' ; value='::' | Trả về '' cho cả ba | Đúng như kết quả mong đợi | Pass |
| U340-BB-07 | Cận biên | value (sau strip, bỏ hậu tố '::'): độ dài sau xử lý 1 | - | value='a' | Trả về 'a :: ' | Đúng như kết quả mong đợi | Pass |
