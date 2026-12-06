# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-170` (`send_outbox_mails`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/queue.py`

Dưới đây là đặc tả Input / Output của unit `send_outbox_mails` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-170 `send_outbox_mails`
`mail/domain/queue.py:175-194` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số keyword-only | `Event` | có `queued_mails.filter(pk__in=mail_pks, state=QueuedMailStates.DRAFT).select_related("event")` trả về 0, 1 hoặc nhiều `QueuedMail` |
| `mail_pks` | tham số keyword-only | `Iterable[int]` | rỗng hoặc danh sách khóa chính (khớp 0, 1 hoặc nhiều mail trạng thái `DRAFT`) |
| `requestor` | tham số keyword-only (mặc định `None`) | `User \| None` | `None` hoặc đối tượng `User` truyền tiếp cho `send_draft` |
| `progress` | tham số keyword-only (mặc định `None`) | `Callable[[int, int], Any] \| None` | `None` hoặc hàm callback nhận `(current, total)` sau mỗi mail |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có mail `DRAFT` nào khớp `mail_pks` (`total == 0`) | Không gọi `send_draft`, không gọi `progress`, trả về `{"count": 0}` |
| Có `total >= 1` mail `DRAFT`, mọi `send_draft` thành công | Gọi `send_draft(mail, requestor=requestor)` cho từng mail; nếu có `progress`, gọi `progress(1, total) ... progress(total, total)`; trả về `{"count": total}` |
| Có mail gặp ngoại lệ khi gọi `send_draft` | Ghi log `logger.exception("Failed to send mail %d", mail.pk)`, không dừng vòng lặp, vẫn gọi `progress(i + 1, total)` (nếu có) và tiếp tục các mail sau; trả về `{"count": total}` |
