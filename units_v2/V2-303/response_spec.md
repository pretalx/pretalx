# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-303` (`queued_mail_filters`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/interfaces/filters.py`

Dưới đây là đặc tả Input / Output của unit `queued_mail_filters` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-303 `queued_mail_filters`
`mail/interfaces/filters.py:58-79` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `context` | tham số | `dict` | mapping có khóa `"sent"` mang giá trị falsy (`False`, `None`, hoặc thiếu khóa `"sent"`); hoặc mang giá trị truthy (`True`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `not context.get("sent")` (chưa gửi / outbox) | Trả về list 3 bộ lọc theo thứ tự: `[SearchFilter(search=search_mails), MailStatusFilter(name="status", field="computed_state", with_counts=True, ...), MailTrackFilter(name="track", field="submissions__track", with_counts=True, count_attr="mail_count", distinct=True, ...)]` |
| `context.get("sent")` là truthy (đã gửi / sent) | Trả về list 2 bộ lọc theo thứ tự: `[SearchFilter(search=search_mails), MailTrackFilter(...)]` (không có `MailStatusFilter`) |
