# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-033` (`send_draft`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/send.py`

Dưới đây là đặc tả Input / Output của unit `send_draft` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-033 `send_draft`
`mail/domain/send.py:53-108` · hàm · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `mail` | tham số | `QueuedMail` | chưa lưu; trạng thái `SENT` / `SENDING`; nháp |
| `mail.event` | DB | `Event` hoặc rỗng | có; không (thư hệ thống) |
| xử lý tín hiệu trước gửi | plugin | — | không làm gì; tự gửi (đặt `sent` / trạng thái) |
| hàng đợi tác vụ | môi trường | — | đưa vào được; lỗi `OSError` / `OperationalError` |
| `requestor`, `orga` | tham số | `User` hoặc `None`, bool | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thư chưa lưu | `RuntimeError("send_draft requires a persisted mail")` |
| Thư `SENT` / `SENDING` | `ValidationError` "This email has been sent already. It cannot be sent again." |
| Có sự kiện | Gửi tín hiệu trước gửi (lỗi của plugin không làm hỏng luồng) |
| Plugin đã gửi thư | Nếu có `sent` mà chưa `SENT` thì đặt `SENT` và lưu; dừng |
| Còn lại | Trạng thái = `SENDING`, xóa thông tin lỗi cũ, lưu; đưa tác vụ gửi vào hàng đợi |
| Đưa vào hàng đợi lỗi | Thư bị đánh dấu thất bại; dừng |
| Đưa vào hàng đợi được | Ghi nhật ký `pretalx.mail.sent` (người nhận + email); có sự kiện thì gửi tín hiệu sau gửi |
