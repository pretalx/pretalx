# U023 · `XLSXSerializer.render` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 249–331)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U023_XLSXSerializer_render.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| table.export_name (tên sheet) | P1: chuỗi hợp lệ; P2: chứa ký tự cấm []:*?/\; P3: None/'History' | - | độ dài UTF-16: 31, 32 ký tự (cắt còn 31) |
| số dòng dữ liệu | P1: 0; P2: >=1 | - | 0, 1, nom=3 |
| giá trị ô (sau format_value) | P1: None (bỏ qua); P2: chuỗi thường; P3: chuỗi có '\n'; P4: URL http(s); P5: bool; P6: date/datetime/time; P7: số | P8: URL quá dài (>2079 ký tự) -> write_url lỗi | không có biên số – chỉ phân hoạch |
| độ rộng cột (pixel, text_width) | P1: <=64 (giữ mặc định); P2: 65..500; P3: >500 (cắt 500) | - | 64, 65, 499, 500, 501 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U023-BB-01 | table.export_name: P1; số dòng dữ liệu: P2; giá trị ô: P2; độ rộng cột: P1 | table mock: export_name='Sessions', as_values() trả header ['ID','Title'] và 3 dòng chuỗi ngắn ['S1','T1'],['S2','T2'],['S3','T3'] | file=BytesIO() | file xlsx hợp lệ; sheet 'Sessions'; dòng 1 in đậm, freeze dòng 1; ô ghi bằng write_string; autofilter A1:B4; properties title='Sessions', author='pretalx'; không gọi set_column_pixels (độ rộng <=64) | Đúng như kết quả mong đợi | Pass |
| U023-BB-02 | table.export_name: P2; giá trị ô: P1 | export_name='a/b:c?'; as_values: header ['ID','Title'], dòng ['S1', None] | file=BytesIO() | tên sheet 'abc'; ô B2 không được ghi (trống) | Đúng như kết quả mong đợi | Pass |
| U023-BB-03 | table.export_name: P3; giá trị ô: P3 | export_name=None; dòng ['S1','a\nb'] | file=BytesIO() | sheet mặc định 'Sheet1'; ô B2 ghi string với format text_wrap | Đúng như kết quả mong đợi | Pass |
| U023-BB-04 | giá trị ô: P4 | giá trị 'https://x.org/a' | XLSXSerializer(event).render(table, file=BytesIO()) | ghi hyperlink (write_url) | Đúng như kết quả mong đợi | Pass |
| U023-BB-05 | giá trị ô: P5 | giá trị True | XLSXSerializer(event).render(table, file=BytesIO()) | write_boolean với format checkbox | Đúng như kết quả mong đợi | Pass |
| U023-BB-06 | giá trị ô: P6 | datetime(2024,1,2,9,30) / date(2024,1,2) / time(9,30) | XLSXSerializer(event).render(table, file=BytesIO()) | write_datetime với num_format 'yyyy-mm-dd hh:mm' / 'yyyy-mm-dd' / 'hh:mm' | Đúng như kết quả mong đợi | Pass |
| U023-BB-07 | giá trị ô: P7 | giá trị Decimal('2.5') | XLSXSerializer(event).render(table, file=BytesIO()) | write_number 2.5 | Đúng như kết quả mong đợi | Pass |
| U023-BB-08 | giá trị ô: P8 | giá trị 'https://x.org/' + 'a'*3000 | XLSXSerializer(event).render(table, file=BytesIO()) | write_url thất bại -> ghi dạng string thường | Đúng như kết quả mong đợi | Pass |
