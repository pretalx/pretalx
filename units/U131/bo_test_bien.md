# U131 · `parse_attributes` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/components.py` (dòng 91–113)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U131_parse_attributes.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U131-BB-07 | Biên | token.split_contents() (số bit thuộc tính): P1 / số thuộc tính: 0; slots: P1 | parser mock compile_filter; props={'label','color'}, slots=() | token '{% button %}' | Trả về {} | Đúng như kết quả mong đợi | Pass |
| U131-BB-08 | Cận biên | token.split_contents() (số bit thuộc tính): P2 / số thuộc tính: 1 | như trên | token "{% button label='Save' %}" | Trả về {'label': parser.compile_filter("'Save'")}; compile_filter gọi 1 lần với "'Save'" | Đúng như kết quả mong đợi | Pass |
| U131-BB-09 | Cận biên | token.split_contents() (số bit thuộc tính): P2 / số thuộc tính: 2 | như trên | token "{% button label='Save' color='danger' %}" | Trả về dict 2 khóa 'label','color' | Đúng như kết quả mong đợi | Pass |
