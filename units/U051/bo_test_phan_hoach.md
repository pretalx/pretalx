# U051 · `get_font_css` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/fonts.py` (dòng 63–101)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U051_get_font_css.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| display_settings['heading_font'] | P1: '' / không có khóa; P2: tên có trong fonts | P3: tên không có trong fonts | không có biên số – chỉ phân hoạch |
| display_settings['text_font'] | P1: ''; P2: có trong fonts | P3: không có trong fonts | không có biên số – chỉ phân hoạch |
| get_fonts(event) | P1: dict có font | P2: {} → '' | không có biên số – chỉ phân hoạch |
| get_font_definitions kết quả | P1: chuỗi khác rỗng; P2: '' (font không có định dạng hỗ trợ) → chỉ :root | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U051-BB-01 | display_settings['heading_font']: P2; display_settings['text_font']: P1; get_fonts(event): P1; get_font_definitions kết quả: P1 | display_settings={'heading_font':'Foo'}; mock get_fonts→{'Foo':{'regular':{'woff2':'f.woff2'}}} | get_font_css(event) | Trả về khối @font-face của Foo + '\n:root {\n  --font-family-title: "Foo", var(--font-fallback);\n}' | Đúng như kết quả mong đợi | Pass |
| U051-BB-02 | display_settings['heading_font']: P1; display_settings['text_font']: P2; get_fonts(event): P1; get_font_definitions kết quả: P1 | display_settings={'text_font':'Foo'}; get_fonts như trên | get_font_css(event) | Khối @font-face của Foo, kết thúc bằng ':root {\n  --font-family: "Foo", var(--font-fallback);\n}'; không có --font-family-title | Đúng như kết quả mong đợi | Pass |
| U051-BB-03 | display_settings['heading_font']: P2; display_settings['text_font']: P2; get_fonts(event): P1; get_font_definitions kết quả: P2 | display_settings={'heading_font':'Foo','text_font':'Foo'}; get_fonts→{'Foo':{'regular':{'otf':'f.otf'}}} | get_font_css(event) | Trả về ':root {\n  --font-family-title: "Foo", var(--font-fallback);\n  --font-family: "Foo", var(--font-fallback);\n}' (không có @font-face) | Đúng như kết quả mong đợi | Pass |
| U051-BB-04 | display_settings['heading_font']: P3 | display_settings={'heading_font':'Bar'} (text_font không có); get_fonts→{'Foo':{...}} | get_font_css(event) | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U051-BB-05 | display_settings['text_font']: P3 | display_settings={'heading_font':'Foo','text_font':'Bar'} (Bar không tồn tại); get_fonts→{'Foo':{'regular':{'woff2':'f.woff2'}}} | get_font_css(event) | Có khối @font-face của Foo; :root chỉ có dòng --font-family-title | Đúng như kết quả mong đợi | Pass |
| U051-BB-06 | get_fonts(event): P2 | display_settings={'heading_font':'Foo'}; get_fonts→{} | get_font_css(event) | Trả về '' | Đúng như kết quả mong đợi | Pass |
