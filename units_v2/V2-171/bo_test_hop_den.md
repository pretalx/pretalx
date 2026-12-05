# Kiểm thử Hộp đen hợp nhất — V2-171 (`delivery_text`)

- **File nguồn:** `src/pretalx/mail/domain/render.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_171_delivery_text.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mail.event | P1: None → trả về nguyên mail.text; P2: có đối tượng event → kiểm tra mail_settings['signature'] | không có |
| Mail.event.mail_settings['signature'] | P1: rỗng ('' / None) → trả về nguyên mail.text; P2: không rỗng và sig.strip().startswith('-- ') là True → nối trực tiếp \n{sig}; P3: không rỗng và sig.strip().startswith('-- ') là False → nối \n-- \n{sig} | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-171-BB-01` | Phân hoạch | mail.event: P1 | Không có | mail(text='Hello', event=None) | 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-02` | Phân hoạch | mail.event: P2; signature: P1 | Không có | mail(text='Hello', event=Event(signature='')) | 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-03` | Phân hoạch | mail.event: P2; signature: P2 | Không có | mail(text='Hello', event=Event(signature='-- \nTeam')) | 'Hello\n-- \nTeam' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-04` | Phân hoạch | mail.event: P2; signature: P2 (có khoảng trắng đầu) | Không có | mail(text='Hello', event=Event(signature='  -- \nTeam')) | 'Hello\n  -- \nTeam' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-05` | Phân hoạch | mail.event: P2; signature: P3 | Không có | mail(text='Hello', event=Event(signature='Best regards')) | 'Hello\n-- \nBest regards' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-06` | Biên | signature: độ dài 0 ('') | Không có | mail(text='Hi', event=Event(signature='')) | 'Hi' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-07` | Cận biên | signature: độ dài 1 ('a') | Không có | mail(text='Hi', event=Event(signature='a')) | 'Hi\n-- \na' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-08` | Cận biên | signature: tiền tố '--' (2 ký tự, thiếu dấu cách cuối) | Không có | mail(text='Hi', event=Event(signature='--')) | 'Hi\n-- \n--' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-09` | Biên | signature: tiền tố '-- ' (3 ký tự, .strip() xóa dấu cách cuối) | Không có | mail(text='Hi', event=Event(signature='-- ')) | 'Hi\n-- \n-- ' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-10` | Cận biên | signature: '-- x' (4 ký tự, sau .strip() bắt đầu bằng '-- ') | Không có | mail(text='Hi', event=Event(signature='-- x')) | 'Hi\n-- x' | Đúng như kết quả mong đợi | **Pass** |
