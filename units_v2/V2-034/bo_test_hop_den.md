# Kiểm thử Hộp đen hợp nhất — V2-034 (`MailSettingsForm.clean`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/config.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_034_MailSettingsForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Smtp_password | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | len placeholder: 23, 24, 25 ký tự '*' |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Smtp_use_custom, Smtp_host, Mail_from, Smtp_use_tls/ssl.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Smtp_password | P1: == '*'*24 (placeholder) → lấy stored; P2: rỗng + có username → lấy stored; P3: rỗng + không username → giữ rỗng; P4: mật khẩu mới | — |
| Smtp_use_custom | P1: False → return sớm; P2: True | — |
| Smtp_host | P1: localhost names; P2: host từ xa | P3: rỗng → lỗi required |
| Mail_from | P1: có | P2: rỗng → lỗi |
| Smtp_use_tls/ssl | P1: chỉ TLS; P2: chỉ SSL; P3: không cái nào (chỉ hợp lệ với localhost) | P4: cả hai → lỗi; P5: không cái nào + host từ xa → lỗi |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U079-BB-01` | Phân hoạch | smtp_password: P1; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P1 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='*'*24, smtp_use_tls=True, smtp_use_ssl=False | cleaned_data['smtp_password']=='old'; không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-02` | Phân hoạch | smtp_password: P2; smtp_use_custom: P2; smtp_host: P1; mail_from: P1; smtp_use_tls/ssl: P3 | stored_password='old'; smtp_use_custom=True, smtp_host='localhost', mail_from='a@x.org', smtp_username='u' | smtp_password='', smtp_use_tls=False, smtp_use_ssl=False | cleaned_data['smtp_password']=='old'; không lỗi (localhost được miễn mã hoá) | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-03` | Phân hoạch | smtp_password: P3; smtp_use_custom: P1 | stored_password='old'; smtp_use_custom=False, smtp_username='', smtp_host='', mail_from='' | smtp_password='' | cleaned_data['smtp_password']=='' (xoá mật khẩu); không lỗi (return sớm, không validate phần còn lại) | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-04` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P2 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=False, smtp_use_ssl=True | cleaned_data['smtp_password']=='newpass'; không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-05` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P3; mail_from: P1; smtp_use_tls/ssl: P1 | stored_password='old'; smtp_use_custom=True, mail_from='a@x.org' | smtp_password='newpass', smtp_host='', smtp_use_tls=True | Lỗi field smtp_host code='required' | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-06` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P2; smtp_use_tls/ssl: P1 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org' | smtp_password='newpass', mail_from='', smtp_use_tls=True | Lỗi field mail_from 'You have to provide a sender address if you use a custom SMTP server.' | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-07` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P4 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=True, smtp_use_ssl=True | Lỗi field smtp_use_tls 'You can activate either SSL or STARTTLS security, but not both at the same time.' | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-08` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P5 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=False, smtp_use_ssl=False | Lỗi field smtp_host 'You have to activate either SSL or STARTTLS security if you use a non-local mailserver ...' | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-09` | Biên | password: 24 '*' (P1) | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*24 | cleaned_data['smtp_password']=='old'; không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-10` | Cận biên | password: 23 '*' | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*23 | cleaned_data['smtp_password']=='*'*23 (coi là mật khẩu mới) | Đúng như kết quả mong đợi | **Pass** |
| `U079-BB-11` | Cận biên | password: 25 '*' | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*25 | cleaned_data['smtp_password']=='*'*25 | Đúng như kết quả mong đợi | **Pass** |
