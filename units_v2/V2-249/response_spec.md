# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-249` (`Command.handle`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/management/commands/sendtestemail.py`

Dưới đây là đặc tả Input / Output của unit `Command.handle` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-249 `Command.handle`
`common/management/commands/sendtestemail.py:21-36` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `options["email"]` | tham số `**options` | `list[str]` | danh sách rỗng `[]`, 1 địa chỉ, hoặc ≥ 2 địa chỉ email |
| kết quả `task_send_transient.apply` | phụ thuộc ngoài | thành công / ngoại lệ | chạy bình thường; ném `OSError`; hoặc ném `smtplib.SMTPException` |
| `self.stdout`, `self.stderr`, `self.style` | thuộc tính `self` | stream & style | luồng xuất chuẩn/lỗi và bộ định dạng `SUCCESS`/`ERROR` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `options["email"]` rỗng | Không gọi `task_send_transient.apply`, không ghi `stdout`/`stderr` |
| Gửi email tới `address` thành công | Gọi `task_send_transient.apply(kwargs={"to": [address], "subject": "pretalx test email", "body": ..., "html": None})` và ghi `self.style.SUCCESS(f"Test email sent to {address}")` ra `self.stdout` |
| Gửi email tới `address` gặp `OSError` hoặc `smtplib.SMTPException` | Bắt ngoại lệ, ghi `self.style.ERROR(f"Failed to send test email to {address}: {e}")` ra `self.stderr` và tiếp tục các địa chỉ còn lại |
| Thiếu khóa `"email"` trong `options` | Ném `KeyError` |
