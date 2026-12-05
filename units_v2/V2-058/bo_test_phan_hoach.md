# U135 · `CSVSerializer.format_value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 136–148)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U135_CSVSerializer_format_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `value (kiểu)`, `options['list_delimiter']`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value (kiểu) | P1: None; P2: bool; P3: list/tuple/set; P4: datetime aware; P5: datetime naive; P6: date/time; P7: khác (int, str, Decimal) | - | không có biên số – chỉ phân hoạch |
| options['list_delimiter'] | P1: 'newline'; P2: 'comma'; P3: thiếu/không hợp lệ -> '\n' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U135-BB-01 | value: P1 | CSVSerializer(event) | None | '' | Đúng như kết quả mong đợi | Pass |
| U135-BB-02 | value: P2 | ngôn ngữ en | True / False | 'Yes' / 'No' | Đúng như kết quả mong đợi | Pass |
| U135-BB-03 | value: P3; options['list_delimiter']: P1 | options list_delimiter='newline' | ['a', None, True] | 'a\n\nYes' | Đúng như kết quả mong đợi | Pass |
| U135-BB-04 | value: P3; options['list_delimiter']: P2 | list_delimiter='comma' | ('a','b') | 'a, b' | Đúng như kết quả mong đợi | Pass |
| U135-BB-05 | value: P3; options['list_delimiter']: P3 | list_delimiter='xyz' | ['a','b'] | 'a\nb' | Đúng như kết quả mong đợi | Pass |
| U135-BB-06 | value: P4 | timezone.override('Europe/Berlin') | datetime(2024,1,1,12,0,tzinfo=UTC) | '2024-01-01T13:00:00+01:00' | Đúng như kết quả mong đợi | Pass |
| U135-BB-07 | value: P5 | - | datetime(2024,1,1,12,0) | '2024-01-01T12:00:00' | Đúng như kết quả mong đợi | Pass |
| U135-BB-08 | value: P6 | - | date(2024,1,2) / time(9,5) | '2024-01-02' / '09:05:00' | Đúng như kết quả mong đợi | Pass |
| U135-BB-09 | value: P7 | - | 0 / Decimal('1.50') | '0' / '1.50' | Đúng như kết quả mong đợi | Pass |
