# U023 · `XLSXSerializer.render` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 249–331)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U023_XLSXSerializer_render.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U023-BB-09 | Biên | tên sheet: 31 ký tự | export_name='A'*31 | XLSXSerializer(event).render(table, file=BytesIO()) | tên sheet 'A'*31 | Đúng như kết quả mong đợi | Pass |
| U023-BB-10 | Biên | số dòng dữ liệu: P1 – 0 dòng | as_values chỉ có header ['ID','Title'] | XLSXSerializer(event).render(table, file=BytesIO()) | chỉ có dòng header; autofilter(0,0,0,1) | Đúng như kết quả mong đợi | Pass |
| U023-BB-11 | Biên | rộng: 64 | mock text_width để cột 0 đạt đúng 64 | XLSXSerializer(event).render(table, file=BytesIO()) | không gọi set_column_pixels cho cột 0 | Đúng như kết quả mong đợi | Pass |
| U023-BB-12 | Biên | rộng: 500 | text_width = 500 | XLSXSerializer(event).render(table, file=BytesIO()) | set_column_pixels(0,0,500) | Đúng như kết quả mong đợi | Pass |
| U023-BB-13 | Cận biên | tên sheet: 32 ký tự | export_name='A'*32 | XLSXSerializer(event).render(table, file=BytesIO()) | tên sheet cắt còn 'A'*31 | Đúng như kết quả mong đợi | Pass |
| U023-BB-14 | Cận biên | dòng: 1 | 1 dòng ['S1','T'] | XLSXSerializer(event).render(table, file=BytesIO()) | ô A2='S1', B2='T'; autofilter A1:B2 | Đúng như kết quả mong đợi | Pass |
| U023-BB-15 | Cận biên | độ rộng cột: P2 – 65 | text_width cột 0 = 65 | XLSXSerializer(event).render(table, file=BytesIO()) | set_column_pixels(0,0,65) | Đúng như kết quả mong đợi | Pass |
| U023-BB-16 | Cận biên | rộng: 499 | text_width = 499 | XLSXSerializer(event).render(table, file=BytesIO()) | set_column_pixels(0,0,499) | Đúng như kết quả mong đợi | Pass |
| U023-BB-17 | Cận biên | độ rộng cột: P3 – 501 | text_width = 501 | XLSXSerializer(event).render(table, file=BytesIO()) | set_column_pixels(0,0,500) (cắt) | Đúng như kết quả mong đợi | Pass |
