# U103 · `get_font_definitions` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/fonts.py` (dòng 23–60)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U103_get_font_definitions.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| selected_fonts | P1: rỗng → ''; P2: tên có trong fonts | P3: tên không có trong fonts → bỏ qua | số font chọn: 0, 1, 2 |
| variant (khóa trong font) | P1: regular/khác; P2: italic; P3: bold; P4: bolditalic | P5: giá trị không phải dict → bỏ qua | không có biên số – chỉ phân hoạch |
| formats | P1: có ít nhất 1 trong woff2/woff/truetype | P2: không có định dạng hỗ trợ → bỏ qua | số định dạng hỗ trợ: 0, 1, 3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U103-BB-01 | selected_fonts: P2; variant (khóa trong font): P2; formats: P1 | fonts={'Foo':{'italic':{'woff':'fonts/foo-i.woff'}}} | selected_fonts=['Foo'] | Chuỗi chứa '  font-style: italic;' và '  font-weight: normal;' và "format('woff')" | Đúng như kết quả mong đợi | Pass |
| U103-BB-02 | selected_fonts: P2; variant (khóa trong font): P3; formats: P1 | fonts={'Foo':{'bold':{'truetype':'fonts/foo-b.ttf'}}} | selected_fonts=['Foo'] | Chuỗi chứa '  font-style: normal;' và '  font-weight: bold;' và "format('truetype')" | Đúng như kết quả mong đợi | Pass |
| U103-BB-03 | selected_fonts: P2; variant (khóa trong font): P4; formats: P1 | fonts={'Foo':{'bolditalic':{'woff2':'f.woff2'}}} | selected_fonts=['Foo'] | Chuỗi chứa '  font-style: italic;' và '  font-weight: bold;' | Đúng như kết quả mong đợi | Pass |
| U103-BB-04 | selected_fonts: P3 | fonts={'Foo':{'regular':{'woff2':'fonts/foo.woff2'}}}, STATIC_URL='/static/' | selected_fonts=['Bar'] | Trả về '' (font không có trong fonts bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
| U103-BB-05 | variant (khóa trong font): P5 | fonts={'Foo':{'sample':'Foo text','regular':{'woff2':'fonts/foo.woff2'}}} | selected_fonts=['Foo'] | Chỉ 1 khối @font-face (cho regular); 'sample' bị bỏ qua | Đúng như kết quả mong đợi | Pass |
