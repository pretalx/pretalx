# Kiểm thử Hộp đen hợp nhất — V2-171 (`delivery_text`)

- **File nguồn:** `src/pretalx/mail/domain/render.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_171_delivery_text.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Chữ ký sự kiện (mail.event.mail_settings['signature']) | Độ dài chuỗi (bước nhảy 1 ký tự) | 12 ký tự | 0 ký tự (rỗng, không thể < 0), 1 ký tự ("a"); quanh tiền tố "-- " (3 ký tự): 2 ký tự ("--"), 3 ký tự ("-- "), 4 ký tự ("-- x") |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Nội dung email (`mail.text`), Sự kiện của email (`mail.event`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Nội dung email (mail.text) | P1: chuỗi văn bản bất kỳ (vd 'Hello') | Không có |
| Sự kiện của email (mail.event) | P1: None → trả về nguyên mail.text; P2: có đối tượng event → kiểm tra chữ ký trong mail_settings | Không có |
| Chữ ký sự kiện (mail.event.mail_settings['signature']) | P1: rỗng ('' hoặc None) → trả về nguyên mail.text; P2: không rỗng và sau strip bắt đầu bằng '-- ' → nối trực tiếp \n{sig}; P3: không rỗng và sau strip không bắt đầu bằng '-- ' → chèn tiền tố \n-- \n{sig} | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-171-BB-01` | Phân hoạch | mail.text: P1; mail.event: P1 | Không có | mail(text='Hello', event=None) | 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-02` | Phân hoạch | mail.text: P1; mail.event: P2; signature: P1 | Không có | mail(text='Hello', event=Event(signature='')) | 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-03` | Phân hoạch | mail.text: P1; mail.event: P2; signature: P2 | Không có | mail(text='Hello', event=Event(signature='-- \nTeam')) | 'Hello\n-- \nTeam' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-04` | Phân hoạch | mail.text: P1; mail.event: P2; signature: P2 (có khoảng trắng đầu) | Không có | mail(text='Hello', event=Event(signature='  -- \nTeam')) | 'Hello\n  -- \nTeam' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-05` | Phân hoạch | mail.text: P1; mail.event: P2; signature: P3 | Không có | mail(text='Hello', event=Event(signature='Best regards')) | 'Hello\n-- \nBest regards' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-06` | Biên | signature: độ dài 0 ('') | Không có | mail(text='Hi', event=Event(signature='')) | 'Hi' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-07` | Cận biên | signature: độ dài 1 ('a') | Không có | mail(text='Hi', event=Event(signature='a')) | 'Hi\n-- \na' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-08` | Cận biên | signature: tiền tố '--' (2 ký tự, thiếu dấu cách cuối) | Không có | mail(text='Hi', event=Event(signature='--')) | 'Hi\n-- \n--' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-09` | Biên | signature: tiền tố '-- ' (3 ký tự, .strip() xóa dấu cách cuối) | Không có | mail(text='Hi', event=Event(signature='-- ')) | 'Hi\n-- \n-- ' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-10` | Cận biên | signature: '-- x' (4 ký tự, sau .strip() bắt đầu bằng '-- ') | Không có | mail(text='Hi', event=Event(signature='-- x')) | 'Hi\n-- x' | Đúng như kết quả mong đợi | **Pass** |
