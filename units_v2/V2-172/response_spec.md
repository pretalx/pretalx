# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-172` (`send_transient`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/send.py`

Dưới đây là đặc tả Input / Output của unit `send_transient` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-172 `send_transient`
`mail/domain/send.py:111-153` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `mail._state.adding` | tham số `mail` | `bool` | `True` (mail chưa lưu CSDL); `False` (mail đã lưu CSDL) |
| `mail.to` | tham số `mail` | `str \| None` | chứa ≥1 địa chỉ người nhận hợp lệ sau `to_recipients`; rỗng / không có người nhận |
| `mail.event` | tham số `mail` | `Event \| None` | đối tượng `Event` có `.pk`; `None` |
| `force_global_backend` | tham số keyword-only (mặc định `False`) | `bool` | `False` (dùng `mail.event.pk` nếu có); `True` (ép `event_id=None`) |
| trạng thái broker (`task_send_transient.apply_async`) | hạ tầng hàng đợi | kết quả gọi | thành công; ném `OSError` hoặc `kombu.exceptions.OperationalError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `mail._state.adding` là `False` | Ném `RuntimeError("send_transient must not be called on a persisted mail")` |
| `to_recipients(mail.to)` rỗng | Ném `ValueError("send_transient called with empty mail.to")` |
| `apply_async` ném `OSError` hoặc `OperationalError` | Ghi `logger.exception(...)`, trả về `None`, không cập nhật `mail.sent` và `mail.state` |
| `apply_async` thành công | Lên lịch `task_send_transient.apply_async` với `event_id = None` (khi `force_global_backend=True` hoặc `mail.event is None`) hoặc `mail.event.pk` (khi `force_global_backend=False` và có `mail.event`), gán `mail.sent = now()` và `mail.state = QueuedMailStates.SENT`, trả về `None` |
