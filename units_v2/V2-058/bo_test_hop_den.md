# Kiểm thử Hộp đen hợp nhất — V2-058 (`CSVSerializer.format_value`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_058_CSVSerializer_format_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value (kiểu) | P1: None; P2: bool; P3: list/tuple/set; P4: datetime aware; P5: datetime naive; P6: date/time; P7: khác (int, str, Decimal) | — |
| Options['list_delimiter'] | P1: 'newline'; P2: 'comma'; P3: thiếu/không hợp lệ -> '\n' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-058-BB-01` | Phân hoạch | value: P1 | CSVSerializer(event) | None | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-02` | Phân hoạch | value: P2 | ngôn ngữ en | True / False | 'Yes' / 'No' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-03` | Phân hoạch | value: P3; options['list_delimiter']: P1 | options list_delimiter='newline' | ['a', None, True] | 'a\n\nYes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-04` | Phân hoạch | value: P3; options['list_delimiter']: P2 | list_delimiter='comma' | ('a','b') | 'a, b' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-05` | Phân hoạch | value: P3; options['list_delimiter']: P3 | list_delimiter='xyz' | ['a','b'] | 'a\nb' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-06` | Phân hoạch | value: P4 | timezone.override('Europe/Berlin') | datetime(2024,1,1,12,0,tzinfo=UTC) | '2024-01-01T13:00:00+01:00' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-07` | Phân hoạch | value: P5 | - | datetime(2024,1,1,12,0) | '2024-01-01T12:00:00' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-08` | Phân hoạch | value: P6 | - | date(2024,1,2) / time(9,5) | '2024-01-02' / '09:05:00' | Đúng như kết quả mong đợi | **Pass** |
| `V2-058-BB-09` | Phân hoạch | value: P7 | - | 0 / Decimal('1.50') | '0' / '1.50' | Đúng như kết quả mong đợi | **Pass** |
