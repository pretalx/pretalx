# Bộ kiểm thử Hộp đen hợp nhất — V2-034 (`MailSettingsForm.clean`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/config.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_034_MailSettingsForm_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `smtp_password` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len placeholder: 23, 24, 25 ký tự '*'.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `smtp_use_custom`, `smtp_host`, `mail_from`, `smtp_use_tls/ssl`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `smtp_password` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: == '*'*24 (placeholder) → lấy stored; P2: rỗng + có username → lấy stored; P3: rỗng + không username → giữ rỗng; P4: mật khẩu mới | - | len placeholder: 23, 24, 25 ký tự '*' |
| `smtp_use_custom` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False → return sớm; P2: True | - | Không có biên số – chỉ phân hoạch |
| `smtp_host` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: localhost names; P2: host từ xa | P3: rỗng → lỗi required | Không có biên số – chỉ phân hoạch |
| `mail_from` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có | P2: rỗng → lỗi | Không có biên số – chỉ phân hoạch |
| `smtp_use_tls/ssl` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: chỉ TLS; P2: chỉ SSL; P3: không cái nào (chỉ hợp lệ với localhost) | P4: cả hai → lỗi; P5: không cái nào + host từ xa → lỗi | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
