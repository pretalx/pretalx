# U068 · `Answer.answer_string` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/question.py` (dòng 533–556)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U068_Answer_answer_string.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `options`, `question.variant`, `answer (text)`, `boolean_answer`, `datetime answer có tz`, `answer_file`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`options`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| question.variant | P1: number/string/text/url; P2: boolean; P3: date; P4: datetime; P5: file; P6: choices/multiple_choice | - | không có biên số – chỉ phân hoạch |
| answer (text) | P1: có giá trị; P2: None/'' | P3: chuỗi ngày không hợp lệ (date/datetime) | không có biên số – chỉ phân hoạch |
| boolean_answer | P1: True; P2: False; P3: None | - | không có biên số – chỉ phân hoạch |
| datetime answer có tz | P1: aware; P2: naive (gán tz event) | - | không có biên số – chỉ phân hoạch |
| answer_file | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| options | P1: 0 option; P2: >=1 | - | số option: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U068-BB-01 | variant: P1; answer: P1 | Q string | answer='hello' | 'hello' | Đúng như kết quả mong đợi | Pass |
| U068-BB-02 | variant: P1; answer: P2 | Q number | answer=None | '' | Đúng như kết quả mong đợi | Pass |
| U068-BB-03 | variant: P2; boolean_answer: P1 | Q boolean | boolean_answer=True | 'Yes' | Đúng như kết quả mong đợi | Pass |
| U068-BB-04 | variant: P2; boolean_answer: P2 | Q boolean | boolean_answer=False | 'No' | Đúng như kết quả mong đợi | Pass |
| U068-BB-05 | variant: P2; boolean_answer: P3 | Q boolean | boolean_answer=None | '' | Đúng như kết quả mong đợi | Pass |
| U068-BB-06 | variant: P3; answer: P1 | Q date, locale en | answer='2026-03-05' | date_format(2026-03-05,'SHORT_DATE_FORMAT') vd '03/05/2026' | Đúng như kết quả mong đợi | Pass |
| U068-BB-07 | variant: P4; answer: P1; datetime tz: P1 | Q datetime, event tz Europe/Berlin | answer='2026-03-05T10:00:00+00:00' | Chuỗi SHORT_DATETIME_FORMAT của 2026-03-05 11:00 (Berlin) | Đúng như kết quả mong đợi | Pass |
| U068-BB-08 | variant: P4; answer: P1; datetime tz: P2 | event tz Europe/Berlin | answer='2026-03-05T10:00:00' | Hiểu là 10:00 Berlin -> SHORT_DATETIME_FORMAT 2026-03-05 10:00 | Đúng như kết quả mong đợi | Pass |
| U068-BB-09 | variant: P5; answer_file: P1 | Q file | answer_file='q/x.pdf' | URL file (vd '/media/q/x.pdf') | Đúng như kết quả mong đợi | Pass |
| U068-BB-10 | variant: P5; answer_file: P2 | Q file | không có answer_file | '' | Đúng như kết quả mong đợi | Pass |
| U068-BB-11 | variant: P6; options: P2 | Q choices | options A('Red') | 'Red' | Đúng như kết quả mong đợi | Pass |
| U068-BB-12 | variant: P3; answer: P2 | Q date | answer=None | fromisoformat('None') lỗi -> trả về None thay vì '' [NGHI LỖI: answer_string trả None, không phải chuỗi] | XFAIL (NGHI LỖI: answer_string trả None, không phải chuỗi) | XFAIL |
| U068-BB-13 | answer: P3 | Q date | answer='not-a-date' | Trả về nguyên 'not-a-date' | Đúng như kết quả mong đợi | Pass |
