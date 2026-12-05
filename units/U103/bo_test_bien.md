# U103 · `get_font_definitions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/fonts.py` (dòng 23–60)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U103_get_font_definitions.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U103-BB-06 | Biên | selected_fonts: P1 / số font chọn: 0 | fonts={'Foo':{'regular':{'woff2':'fonts/foo.woff2'}}}, STATIC_URL='/static/' | selected_fonts=[] | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U103-BB-07 | Biên | formats: P1 / số định dạng hỗ trợ: 3 | fonts={'Foo':{'regular':{'truetype':'a.ttf','woff':'a.woff','woff2':'a.woff2'}}} | selected_fonts=['Foo'] | Dòng src theo thứ tự cố định: "src: url('/static/a.woff2') format('woff2'), url('/static/a.woff') format('woff'), url('/static/a.ttf') format('truetype');" | Đúng như kết quả mong đợi | Pass |
| U103-BB-08 | Biên | formats: P2 / số định dạng hỗ trợ: 0 | fonts={'Foo':{'regular':{'otf':'a.otf'}}} | selected_fonts=['Foo'] | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U103-BB-09 | Cận biên | selected_fonts: P2 / số font chọn: 1; variant (khóa trong font): P1; formats: P1 / số định dạng: 1 | fonts={'Foo':{'regular':{'woff2':'fonts/foo.woff2'}}}, STATIC_URL='/static/' | selected_fonts=['Foo'] | Trả về '@font-face {\n  font-family: "Foo";\n  font-style: normal;\n  font-weight: normal;\n  src: url('/static/fonts/foo.woff2') format('woff2');\n  font-display: swap;\n}' | Đúng như kết quả mong đợi | Pass |
| U103-BB-10 | Cận biên | selected_fonts: P2 / số font chọn: 2 | fonts có 'Foo' và 'Bar' (mỗi font 1 regular woff2) | selected_fonts=['Foo','Bar'] | Trả về 2 khối @font-face nối bằng '\n', theo thứ tự Foo rồi Bar | Đúng như kết quả mong đợi | Pass |
