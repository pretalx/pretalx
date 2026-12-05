# Bộ kiểm thử Hộp đen hợp nhất — V2-018 (`Answer.answer_string`)

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_018_Answer_answer_string.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `options` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số option: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `question.variant`, `answer (text)`, `boolean_answer`, `datetime answer có tz`, `answer_file`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `question.variant` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: number/string/text/url; P2: boolean; P3: date; P4: datetime; P5: file; P6: choices/multiple_choice | - | Không có biên số – chỉ phân hoạch |
| `answer (text)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có giá trị; P2: None/'' | P3: chuỗi ngày không hợp lệ (date/datetime) | Không có biên số – chỉ phân hoạch |
| `boolean_answer` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False; P3: None | - | Không có biên số – chỉ phân hoạch |
| `datetime answer có tz` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: aware; P2: naive (gán tz event) | - | Không có biên số – chỉ phân hoạch |
| `answer_file` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có; P2: không | - | Không có biên số – chỉ phân hoạch |
| `options` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0 option; P2: >=1 | - | số option: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U068-BB-01` | Phân hoạch | variant: P1; answer: P1 | Q string | answer='hello' | 'hello' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-02` | Phân hoạch | variant: P1; answer: P2 | Q number | answer=None | '' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-03` | Phân hoạch | variant: P2; boolean_answer: P1 | Q boolean | boolean_answer=True | 'Yes' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-04` | Phân hoạch | variant: P2; boolean_answer: P2 | Q boolean | boolean_answer=False | 'No' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-05` | Phân hoạch | variant: P2; boolean_answer: P3 | Q boolean | boolean_answer=None | '' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-06` | Phân hoạch | variant: P3; answer: P1 | Q date, locale en | answer='2026-03-05' | date_format(2026-03-05,'SHORT_DATE_FORMAT') vd '03/05/2026' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-07` | Phân hoạch | variant: P4; answer: P1; datetime tz: P1 | Q datetime, event tz Europe/Berlin | answer='2026-03-05T10:00:00+00:00' | Chuỗi SHORT_DATETIME_FORMAT của 2026-03-05 11:00 (Berlin) | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-08` | Phân hoạch | variant: P4; answer: P1; datetime tz: P2 | event tz Europe/Berlin | answer='2026-03-05T10:00:00' | Hiểu là 10:00 Berlin -> SHORT_DATETIME_FORMAT 2026-03-05 10:00 | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-09` | Phân hoạch | variant: P5; answer_file: P1 | Q file | answer_file='q/x.pdf' | URL file (vd '/media/q/x.pdf') | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-10` | Phân hoạch | variant: P5; answer_file: P2 | Q file | không có answer_file | '' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-11` | Phân hoạch | variant: P6; options: P2 | Q choices | options A('Red') | 'Red' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-12` | Phân hoạch | variant: P3; answer: P2 | Q date | answer=None | fromisoformat('None') lỗi -> trả về None thay vì '' [NGHI LỖI: answer_string trả None, không phải chuỗi] | XFAIL (NGHI LỖI: answer_string trả None, không phải chuỗi) | **XFAIL** |
| `U068-BB-13` | Phân hoạch | answer: P3 | Q date | answer='not-a-date' | Trả về nguyên 'not-a-date' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-14` | Biên | options: 0 (P1) | Q choices | không option | '' | Đúng như kết quả mong đợi | **Pass** |
| `U068-BB-15` | Cận biên | options: 2 (P2) | Q multiple_choice | options A('Red'), B('Blue') | 'Red, Blue' | Đúng như kết quả mong đợi | **Pass** |
