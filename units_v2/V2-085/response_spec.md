# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-085` (`OutboxSend.single_send`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/mails.py`

Dưới đây là đặc tả Input / Output của unit `OutboxSend.single_send` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-085 `OutboxSend.single_send`
`orga/views/mails.py:164-189` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.kwargs.get("pk")` / `self.request.event.queued_mails.get(pk=...)` | `self` / CSDL | int \| str / QueuedMail | không tồn tại (`QueuedMail.DoesNotExist`); hoặc tồn tại đối tượng `mail` |
| `mail.state` | trạng thái `mail` | `QueuedMailStates` | `QueuedMailStates.DRAFT` (hợp lệ để gửi); hoặc trạng thái khác (`SENT`, `FAILED`, ...) |
| `get_send_mail_exceptions(request)` | hàm kiểm tra điều kiện gửi | list[str] | rỗng `[]` (không có lỗi); hoặc danh sách 1+ thông báo lỗi |
| `request.headers.get("HX-Request")` | `request` | str \| None | truthy (yêu cầu HTMX, vd `"true"`); hoặc `None`/falsy (yêu cầu HTTP thường) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `QueuedMail.DoesNotExist` | Ghi `messages.error` ("This email either does not exist or cannot be sent because it was sent already.") và redirect tới `outbox` |
| `mail.state != QueuedMailStates.DRAFT` | Ghi `messages.error` ("This email had been sent already.") và redirect tới `outbox` |
| `mail.state == DRAFT` và `errors` không rỗng | Ghi `messages.error` cho từng phần tử trong `errors`, không gọi `send_draft`, redirect tới `outbox` |
| `mail.state == DRAFT`, `errors` rỗng, có header `HX-Request` | Gọi `send_draft(mail, requestor=self.request.user)` và trả về `HttpResponse(status=200)` có header `HX-Trigger: updateSidebarCount` |
| `mail.state == DRAFT`, `errors` rỗng, không có header `HX-Request` | Gọi `send_draft(mail, requestor=self.request.user)`, ghi `messages.success` ("The email has been sent.") và redirect tới `outbox` |
