# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-081` (`resolve_envelope`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/smtp.py`

Dưới đây là đặc tả Input / Output của unit `resolve_envelope` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-081 `resolve_envelope`
`mail/domain/smtp.py:102-127` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` hoặc `None` | `None`; có |
| `reply_to` | tham số | list, chuỗi phẩy ngăn cách, hoặc rỗng | — |
| cài đặt mail của sự kiện | DB | dict | `smtp_use_custom`; `mail_from` (rỗng / có); `reply_to` (rỗng / có) |
| `event.email`, `event.name` | DB | str | — |
| `MAIL_FROM` | cấu hình | str | — |

**Output**: `(người gửi, list reply_to, backend)`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `reply_to` đổi thành list, bỏ phần tử rỗng |
| Không có sự kiện | Người gửi = `"pretalx" <MAIL_FROM>`; backend mặc định |
| Có sự kiện | Backend theo U243; người gửi hiển thị tên sự kiện |
| — Dùng SMTP riêng và có `mail_from` | Địa chỉ gửi = `mail_from` |
| — Còn lại | Địa chỉ gửi = `MAIL_FROM` |
| — `reply_to` rỗng | Dùng `reply_to` của cài đặt sự kiện |
| — Vẫn rỗng và địa chỉ gửi là `MAIL_FROM` | `reply_to` = [email của sự kiện] (kèm tên sự kiện) |
