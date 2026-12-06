# Kiểm thử Hộp đen hợp nhất — V2-018 (`Answer.answer_string`)

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_018_Answer_answer_string.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lựa chọn (options) | Số lượng phần tử (bước nhảy 1) | 3 lựa chọn | 0, 1, 2 lựa chọn (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Loại câu hỏi (question.variant), Nội dung trả lời (answer), Câu trả lời đúng/sai (boolean_answer), Múi giờ chuỗi ngày giờ, Tệp đính kèm (answer_file).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Loại câu hỏi (question.variant) | P1: number/string/text/url; P2: boolean; P3: date; P4: datetime; P5: file; P6: choices/multiple_choice | — |
| Nội dung trả lời (answer) | P1: có giá trị; P2: None hoặc chuỗi rỗng | P3: chuỗi ngày không hợp lệ (khi loại câu hỏi là date/datetime) |
| Câu trả lời đúng/sai (boolean_answer) | P1: True; P2: False; P3: None | — |
| Múi giờ chuỗi ngày giờ | P1: có múi giờ (aware); P2: không có múi giờ (naive) | — |
| Tệp đính kèm (answer_file) | P1: có tệp; P2: không có tệp | — |
| Số lựa chọn (options) | P1: 0 lựa chọn; P2: từ 1 lựa chọn trở lên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-018-BB-01` | Phân hoạch | variant: P1; answer: P1 | Q string | answer='hello' | 'hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-02` | Phân hoạch | variant: P1; answer: P2 | Q number | answer=None | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-03` | Phân hoạch | variant: P2; boolean_answer: P1 | Q boolean | boolean_answer=True | 'Yes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-04` | Phân hoạch | variant: P2; boolean_answer: P2 | Q boolean | boolean_answer=False | 'No' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-05` | Phân hoạch | variant: P2; boolean_answer: P3 | Q boolean | boolean_answer=None | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-06` | Phân hoạch | variant: P3; answer: P1 | Q date, locale en | answer='2026-03-05' | date_format(2026-03-05,'SHORT_DATE_FORMAT') vd '03/05/2026' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-07` | Phân hoạch | variant: P4; answer: P1; datetime tz: P1 | Q datetime, event tz Europe/Berlin | answer='2026-03-05T10:00:00+00:00' | Chuỗi SHORT_DATETIME_FORMAT của 2026-03-05 11:00 (Berlin) | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-08` | Phân hoạch | variant: P4; answer: P1; datetime tz: P2 | event tz Europe/Berlin | answer='2026-03-05T10:00:00' | Hiểu là 10:00 Berlin -> SHORT_DATETIME_FORMAT 2026-03-05 10:00 | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-09` | Phân hoạch | variant: P5; answer_file: P1 | Q file | answer_file='q/x.pdf' | URL file (vd '/media/q/x.pdf') | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-10` | Phân hoạch | variant: P5; answer_file: P2 | Q file | không có answer_file | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-11` | Phân hoạch | variant: P6; options: P2 | Q choices | options A('Red') | 'Red' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-12` | Phân hoạch | variant: P3; answer: P2 | Q date | answer=None | fromisoformat('None') lỗi -> trả về None thay vì '' [NGHI LỖI: answer_string trả None, không phải chuỗi] | Fail (NGHI LỖI: answer_string trả None, không phải chuỗi) | **Fail** |
| `V2-018-BB-13` | Phân hoạch | answer: P3 | Q date | answer='not-a-date' | Trả về nguyên 'not-a-date' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-14` | Biên | options: 0 (P1) | Q choices | không option | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-15` | Cận biên | options: 2 (P2) | Q multiple_choice | options A('Red'), B('Blue') | 'Red, Blue' | Đúng như kết quả mong đợi | **Pass** |
