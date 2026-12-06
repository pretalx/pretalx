# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-171` (`delivery_text`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/render.py`

Dưới đây là đặc tả Input / Output của unit `delivery_text` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-171 `delivery_text`
`mail/domain/render.py:198-207` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `mail.text` | tham số `mail` | `str` | nội dung văn bản thuần của email |
| `mail.event` | tham số `mail` | `Event \| None` | `None` hoặc đối tượng `event` có `mail_settings["signature"]` |
| `mail.event.mail_settings["signature"]` | thuộc tính `mail.event` | `str \| None` | rỗng (`""` / `None`); không rỗng và sau `.strip()` bắt đầu bằng `"-- "`; không rỗng và sau `.strip()` không bắt đầu bằng `"-- "` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `mail.event` là `None` hoặc `mail.event.mail_settings["signature"]` rỗng/falsy | Trả về nguyên `mail.text` |
| Có chữ ký và `sig.strip().startswith("-- ")` là `True` | Trả về `f"{mail.text}\n{sig}"` (giữ nguyên `sig`) |
| Có chữ ký và `sig.strip().startswith("-- ")` là `False` | Chèn tiền tố `"-- \n"` trước `sig`, trả về `f"{mail.text}\n-- \n{sig}"` |
