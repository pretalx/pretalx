# Bộ kiểm thử Hộp đen hợp nhất — V2-058 (`CSVSerializer.format_value`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_058_CSVSerializer_format_value.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value (kiểu)`, `options['list_delimiter']`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value (kiểu)` | float / Decimal (ε = 0.01) | giá trị giữa miền (2 chữ số thập phân) | P1: None; P2: bool; P3: list/tuple/set; P4: datetime aware; P5: datetime naive; P6: date/time; P7: khác (int, str, Decimal) | - | không có biên số – chỉ phân hoạch |
| `options['list_delimiter']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'newline'; P2: 'comma'; P3: thiếu/không hợp lệ -> '\n' | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U135-BB-01` | Phân hoạch | value: P1 | CSVSerializer(event) | None | '' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-02` | Phân hoạch | value: P2 | ngôn ngữ en | True / False | 'Yes' / 'No' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-03` | Phân hoạch | value: P3; options['list_delimiter']: P1 | options list_delimiter='newline' | ['a', None, True] | 'a\n\nYes' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-04` | Phân hoạch | value: P3; options['list_delimiter']: P2 | list_delimiter='comma' | ('a','b') | 'a, b' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-05` | Phân hoạch | value: P3; options['list_delimiter']: P3 | list_delimiter='xyz' | ['a','b'] | 'a\nb' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-06` | Phân hoạch | value: P4 | timezone.override('Europe/Berlin') | datetime(2024,1,1,12,0,tzinfo=UTC) | '2024-01-01T13:00:00+01:00' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-07` | Phân hoạch | value: P5 | - | datetime(2024,1,1,12,0) | '2024-01-01T12:00:00' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-08` | Phân hoạch | value: P6 | - | date(2024,1,2) / time(9,5) | '2024-01-02' / '09:05:00' | Đúng như kết quả mong đợi | **Pass** |
| `U135-BB-09` | Phân hoạch | value: P7 | - | 0 / Decimal('1.50') | '0' / '1.50' | Đúng như kết quả mong đợi | **Pass** |
