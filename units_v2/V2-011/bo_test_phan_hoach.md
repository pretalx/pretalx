# U027 · `QuestionColumn.value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 527–557)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U027_QuestionColumn_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Input [self, record, table] → answer`, `Input [self, record, table] → variant`, `answer_file (file)`, `Input [self, record, table] → answer.answer (date/datetime)`, `Input [self, record, table] → answer.answer (number)`, `answer_string`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, record, table] → answer | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |
| Input [self, record, table] → variant | P1: multiple_choice; P2: boolean; P3: file; P4: date; P5: datetime; P6: number; P7: text/string khác | - | không có biên số – chỉ phân hoạch |
| answer_file (file) | P1: có; P2: rỗng | - | không có biên số – chỉ phân hoạch |
| Input [self, record, table] → answer.answer (date/datetime) | P1: chuỗi ISO hợp lệ (naive/aware) | P2: không parse được | không có biên số – chỉ phân hoạch |
| Input [self, record, table] → answer.answer (number) | P1: số hữu hạn | P2: không phải số; P3: NaN/Infinity | không có biên số – chỉ phân hoạch |
| answer_string | P1: khác rỗng; P2: rỗng | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U027-BB-01 | answer: P2 | table.get_answer_for_question trả None | column.value(record, table) | None | Đúng như kết quả mong đợi | Pass |
| U027-BB-02 | answer: P1; variant: P1 | options ['A','B'] | column.value(record, table) | ['A','B'] | Đúng như kết quả mong đợi | Pass |
| U027-BB-03 | variant: P2 | boolean_answer=True | column.value(record, table) | True | Đúng như kết quả mong đợi | Pass |
| U027-BB-04 | variant: P3; answer_file: P1 | answer_file.url='/media/a.pdf', base url 'https://x.org' | column.value(record, table) | 'https://x.org/media/a.pdf' | Đúng như kết quả mong đợi | Pass |
| U027-BB-05 | variant: P3; answer_file: P2 | answer_file rỗng | column.value(record, table) | None | Đúng như kết quả mong đợi | Pass |
| U027-BB-06 | variant: P4; answer.answer (date/datetime): P1 | answer='2024-05-01' | column.value(record, table) | date(2024,5,1) | Đúng như kết quả mong đợi | Pass |
| U027-BB-07 | variant: P5; answer.answer (date/datetime): P1 | answer='2024-05-01T10:00:00', event.tz=Europe/Berlin | column.value(record, table) | datetime 2024-05-01 10:00 tzinfo=Europe/Berlin | Đúng như kết quả mong đợi | Pass |
| U027-BB-08 | variant: P6; answer.answer (number): P1 | answer='12.5' | column.value(record, table) | Decimal('12.5') | Đúng như kết quả mong đợi | Pass |
| U027-BB-09 | variant: P7; answer_string: P1 | variant text, answer_string='Xin chào' | column.value(record, table) | 'Xin chào' | Đúng như kết quả mong đợi | Pass |
| U027-BB-10 | variant: P7; answer_string: P2 | variant text, answer_string='' | column.value(record, table) | None | Đúng như kết quả mong đợi | Pass |
| U027-BB-11 | answer.answer (date/datetime): P2 | variant date, answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | Pass |
| U027-BB-12 | answer.answer (number): P2 | answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | Pass |
| U027-BB-13 | answer.answer (number): P3 | answer='NaN', answer_string='NaN' | column.value(record, table) | 'NaN' (không trả Decimal không hữu hạn) | Đúng như kết quả mong đợi | Pass |
| U027-BB-14 | answer.answer (number): P2 | variant number, answer=None (không phải chuỗi số) | column.value(record, table) | kỳ vọng None; thực tế TypeError từ Decimal(None) (chỉ bắt InvalidOperation) [NGHI LỖI] | XFAIL (NGHI LỖI: Decimal(None) gây TypeError (chỉ bắt InvalidOperation)) | XFAIL |
