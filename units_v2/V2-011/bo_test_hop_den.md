# Kiểm thử Hộp đen hợp nhất — V2-011 (`QuestionColumn.value`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_011_QuestionColumn_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Answer | P1: có; P2: None | — |
| Variant | P1: multiple_choice; P2: boolean; P3: file; P4: date; P5: datetime; P6: number; P7: text/string khác | — |
| Answer_file (file) | P1: có; P2: rỗng | — |
| Answer.answer (date/datetime) | P1: chuỗi ISO hợp lệ (naive/aware) | P2: không parse được |
| Answer.answer (number) | P1: số hữu hạn | P2: không phải số; P3: NaN/Infinity |
| Answer_string | P1: khác rỗng; P2: rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-011-BB-01` | Phân hoạch | answer: P2 | table.get_answer_for_question trả None | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-02` | Phân hoạch | answer: P1; variant: P1 | options ['A','B'] | column.value(record, table) | ['A','B'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-03` | Phân hoạch | variant: P2 | boolean_answer=True | column.value(record, table) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-04` | Phân hoạch | variant: P3; answer_file: P1 | answer_file.url='/media/a.pdf', base url 'https://x.org' | column.value(record, table) | 'https://x.org/media/a.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-05` | Phân hoạch | variant: P3; answer_file: P2 | answer_file rỗng | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-06` | Phân hoạch | variant: P4; answer.answer (date/datetime): P1 | answer='2024-05-01' | column.value(record, table) | date(2024,5,1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-07` | Phân hoạch | variant: P5; answer.answer (date/datetime): P1 | answer='2024-05-01T10:00:00', event.tz=Europe/Berlin | column.value(record, table) | datetime 2024-05-01 10:00 tzinfo=Europe/Berlin | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-08` | Phân hoạch | variant: P6; answer.answer (number): P1 | answer='12.5' | column.value(record, table) | Decimal('12.5') | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-09` | Phân hoạch | variant: P7; answer_string: P1 | variant text, answer_string='Xin chào' | column.value(record, table) | 'Xin chào' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-10` | Phân hoạch | variant: P7; answer_string: P2 | variant text, answer_string='' | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-11` | Phân hoạch | answer.answer (date/datetime): P2 | variant date, answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-12` | Phân hoạch | answer.answer (number): P2 | answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-13` | Phân hoạch | answer.answer (number): P3 | answer='NaN', answer_string='NaN' | column.value(record, table) | 'NaN' (không trả Decimal không hữu hạn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-14` | Phân hoạch | answer.answer (number): P2 | variant number, answer=None (không phải chuỗi số) | column.value(record, table) | kỳ vọng None; thực tế TypeError từ Decimal(None) (chỉ bắt InvalidOperation) [NGHI LỖI] | Fail (NGHI LỖI: Decimal(None) gây TypeError (chỉ bắt InvalidOperation)) | **Fail** |
