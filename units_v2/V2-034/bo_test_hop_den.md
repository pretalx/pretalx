# Kiểm thử Hộp đen hợp nhất — V2-034 (`MailSettingsForm.clean`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/config.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_034_MailSettingsForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mật khẩu SMTP (smtp_password) | Độ dài chuỗi (bước nhảy 1 ký tự) | 7 ký tự ('newpass') | Mốc giữ chỗ 24 ký tự '*': 23, 24, 25 ký tự '*' |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Dùng máy chủ SMTP riêng (smtp_use_custom), Địa chỉ máy chủ SMTP (smtp_host), Địa chỉ người gửi (mail_from), Dùng mã hóa TLS (smtp_use_tls), Dùng mã hóa SSL (smtp_use_ssl).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mật khẩu SMTP (smtp_password) | P1: Chuỗi giữ chỗ 24 ký tự '*' → giữ mật khẩu đã lưu; P2: Rỗng khi có tên đăng nhập → giữ mật khẩu đã lưu; P3: Rỗng khi không có tên đăng nhập → xóa mật khẩu; P4: Mật khẩu mới khác rỗng | — |
| Dùng máy chủ SMTP riêng (smtp_use_custom) | P1: Tắt (False) → bỏ qua kiểm tra các trường còn lại; P2: Bật (True) → kiểm tra đầy đủ | — |
| Địa chỉ máy chủ SMTP (smtp_host) | P1: Địa chỉ máy cục bộ (127.0.0.1, ::1, [::1], localhost, localhost.localdomain); P2: Địa chỉ máy chủ từ xa | P3: Rỗng khi bật SMTP riêng → lỗi bắt buộc (required) |
| Địa chỉ người gửi (mail_from) | P1: Có địa chỉ hợp lệ | P2: Rỗng khi bật SMTP riêng → lỗi thiếu địa chỉ người gửi |
| Dùng mã hóa TLS (smtp_use_tls) | P1: Bật (True) khi SSL tắt; P2: Tắt (False) khi dùng SSL hoặc máy cục bộ | P3: Bật đồng thời với SSL → lỗi ở smtp_use_tls; P4: Tắt cùng với SSL trên máy chủ từ xa → lỗi ở smtp_host |
| Dùng mã hóa SSL (smtp_use_ssl) | P1: Bật (True) khi TLS tắt; P2: Tắt (False) khi dùng TLS hoặc máy cục bộ | P3: Bật đồng thời với TLS → lỗi ở smtp_use_tls; P4: Tắt cùng với TLS trên máy chủ từ xa → lỗi ở smtp_host |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-034-BB-01` | Phân hoạch | smtp_password: P1; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls: P1; smtp_use_ssl: P2 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='*'*24, smtp_use_tls=True, smtp_use_ssl=False | cleaned_data['smtp_password']=='old'; không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-02` | Phân hoạch | smtp_password: P2; smtp_use_custom: P2; smtp_host: P1; mail_from: P1; smtp_use_tls: P2; smtp_use_ssl: P2 | stored_password='old'; smtp_use_custom=True, smtp_host='localhost', mail_from='a@x.org', smtp_username='u' | smtp_password='', smtp_use_tls=False, smtp_use_ssl=False | cleaned_data['smtp_password']=='old'; không lỗi (localhost được miễn mã hóa) | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-03` | Phân hoạch | smtp_password: P3; smtp_use_custom: P1 | stored_password='old'; smtp_use_custom=False, smtp_username='', smtp_host='', mail_from='' | smtp_password='' | cleaned_data['smtp_password']=='' (xóa mật khẩu); không lỗi (thoát sớm, không kiểm tra phần còn lại) | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-04` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls: P2; smtp_use_ssl: P1 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=False, smtp_use_ssl=True | cleaned_data['smtp_password']=='newpass'; không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-05` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P3; mail_from: P1; smtp_use_tls: P1 | stored_password='old'; smtp_use_custom=True, mail_from='a@x.org' | smtp_password='newpass', smtp_host='', smtp_use_tls=True | Lỗi ở trường smtp_host với code='required' | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-06` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P2; smtp_use_tls: P1 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org' | smtp_password='newpass', mail_from='', smtp_use_tls=True | Lỗi ở trường mail_from 'You have to provide a sender address if you use a custom SMTP server.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-07` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls: P3; smtp_use_ssl: P3 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=True, smtp_use_ssl=True | Lỗi ở trường smtp_use_tls 'You can activate either SSL or STARTTLS security, but not both at the same time.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-08` | Phân hoạch | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls: P4; smtp_use_ssl: P4 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=False, smtp_use_ssl=False | Lỗi ở trường smtp_host 'You have to activate either SSL or STARTTLS security if you use a non-local mailserver ...' | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-09` | Biên | smtp_password: đúng mốc 24 ký tự '*' | stored_password='old'; dữ liệu nền hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*24 | cleaned_data['smtp_password']=='old'; không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-10` | Cận biên | smtp_password: cận biên dưới 23 ký tự '*' | stored_password='old'; dữ liệu nền hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*23 | cleaned_data['smtp_password']=='*'*23 (coi là mật khẩu mới) | Đúng như kết quả mong đợi | **Pass** |
| `V2-034-BB-11` | Cận biên | smtp_password: cận biên trên 25 ký tự '*' | stored_password='old'; dữ liệu nền hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*25 | cleaned_data['smtp_password']=='*'*25 (coi là mật khẩu mới) | Đúng như kết quả mong đợi | **Pass** |
