# Bộ kiểm thử Hộp đen hợp nhất — V2-011 (`QuestionColumn.value`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_011_QuestionColumn_value.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [self, record, table] → answer`, `Input [self, record, table] → variant`, `answer_file (file)`, `Input [self, record, table] → answer.answer (date/datetime)`, `Input [self, record, table] → answer.answer (number)`, `answer_string`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Input [self, record, table] → answer` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |
| `Input [self, record, table] → variant` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: multiple_choice; P2: boolean; P3: file; P4: date; P5: datetime; P6: number; P7: text/string khác | - | không có biên số – chỉ phân hoạch |
| `answer_file (file)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: rỗng | - | không có biên số – chỉ phân hoạch |
| `Input [self, record, table] → answer.answer (date/datetime)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: chuỗi ISO hợp lệ (naive/aware) | P2: không parse được | không có biên số – chỉ phân hoạch |
| `Input [self, record, table] → answer.answer (number)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: số hữu hạn | P2: không phải số; P3: NaN/Infinity | không có biên số – chỉ phân hoạch |
| `answer_string` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: khác rỗng; P2: rỗng | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U027-BB-01` | Phân hoạch | answer: P2 | table.get_answer_for_question trả None | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-02` | Phân hoạch | answer: P1; variant: P1 | options ['A','B'] | column.value(record, table) | ['A','B'] | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-03` | Phân hoạch | variant: P2 | boolean_answer=True | column.value(record, table) | True | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-04` | Phân hoạch | variant: P3; answer_file: P1 | answer_file.url='/media/a.pdf', base url 'https://x.org' | column.value(record, table) | 'https://x.org/media/a.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-05` | Phân hoạch | variant: P3; answer_file: P2 | answer_file rỗng | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-06` | Phân hoạch | variant: P4; answer.answer (date/datetime): P1 | answer='2024-05-01' | column.value(record, table) | date(2024,5,1) | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-07` | Phân hoạch | variant: P5; answer.answer (date/datetime): P1 | answer='2024-05-01T10:00:00', event.tz=Europe/Berlin | column.value(record, table) | datetime 2024-05-01 10:00 tzinfo=Europe/Berlin | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-08` | Phân hoạch | variant: P6; answer.answer (number): P1 | answer='12.5' | column.value(record, table) | Decimal('12.5') | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-09` | Phân hoạch | variant: P7; answer_string: P1 | variant text, answer_string='Xin chào' | column.value(record, table) | 'Xin chào' | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-10` | Phân hoạch | variant: P7; answer_string: P2 | variant text, answer_string='' | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-11` | Phân hoạch | answer.answer (date/datetime): P2 | variant date, answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-12` | Phân hoạch | answer.answer (number): P2 | answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-13` | Phân hoạch | answer.answer (number): P3 | answer='NaN', answer_string='NaN' | column.value(record, table) | 'NaN' (không trả Decimal không hữu hạn) | Đúng như kết quả mong đợi | **Pass** |
| `U027-BB-14` | Phân hoạch | answer.answer (number): P2 | variant number, answer=None (không phải chuỗi số) | column.value(record, table) | kỳ vọng None; thực tế TypeError từ Decimal(None) (chỉ bắt InvalidOperation) [NGHI LỖI] | XFAIL (NGHI LỖI: Decimal(None) gây TypeError (chỉ bắt InvalidOperation)) | **XFAIL** |
