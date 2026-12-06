# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-034` (`MailSettingsForm.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/interfaces/forms/config.py`

Dưới đây là đặc tả Input / Output của unit `MailSettingsForm.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-034 `MailSettingsForm.clean`
`mail/interfaces/forms/config.py:92-146` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `smtp_password` | form | str | chuỗi giữ chỗ; rỗng (có / không có `smtp_username`); mật khẩu mới |
| `smtp_use_custom` | form | bool | True; False |
| `smtp_host` | form | str | rỗng; host cục bộ (`127.0.0.1`, `::1`, `[::1]`, `localhost`, `localhost.localdomain`); host khác |
| `mail_from` | form | str | rỗng; có |
| `smtp_use_tls`, `smtp_use_ssl` | form | bool | cả hai; một; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mật khẩu là chuỗi giữ chỗ, hoặc rỗng mà có tên đăng nhập | Giữ mật khẩu đã lưu |
| Không dùng SMTP riêng | Không kiểm tra thêm |
| Thiếu `smtp_host` | Lỗi bắt buộc ở `smtp_host` |
| Thiếu `mail_from` | Lỗi "You have to provide a sender address if you use a custom SMTP server." |
| Bật cả TLS và SSL | Lỗi ở `smtp_use_tls` "You can activate either SSL or STARTTLS security, but not both …" |
| Không mã hóa và host không cục bộ (kể cả rỗng) | Lỗi ở `smtp_host` "You have to activate either SSL or STARTTLS security if you use a non-local mailserver …" |
