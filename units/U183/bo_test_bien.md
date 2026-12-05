# U183 · `RequestRequire.validate_tag_count` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/forms.py` (dòng 218–225)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U183_RequestRequire_validate_tag_count.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U183-BB-08 | Biên | số tag (len(value)): P1 (biên count=min=2) | - | value=[t1,t2], min=2, max=4 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U183-BB-09 | Biên | số tag (len(value)): P1 (biên count=max=4) | - | value=[t1,t2,t3,t4], min=2, max=4 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U183-BB-10 | Cận biên | số tag (len(value)): P2 (cận biên count=min-1=1) | - | value=[t1], min=2, max=4 | ValidationError 'Please select between 2 and 4 tags. You selected 1 tags.' | Đúng như kết quả mong đợi | Pass |
| U183-BB-11 | Cận biên | số tag (len(value)): P3 (cận biên count=max+1=5) | - | value=[t1..t5] (5 tag), min=2, max=4 | ValidationError 'Please select between 2 and 4 tags. You selected 5 tags.' | Đúng như kết quả mong đợi | Pass |
