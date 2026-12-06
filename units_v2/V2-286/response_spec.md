# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-286` (`activate_event`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/event.py`

Dưới đây là đặc tả Input / Output của unit `activate_event` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-286 `activate_event`
`event/domain/event.py:452-465` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | Event | đối tượng sự kiện (có `is_public`, `save()`, `log_action(...)`), có thể có hoặc không có điều kiện chặn từ `activation_blockers` |
| `user` | tham số từ khóa | User | người thực hiện kích hoạt sự kiện |
| `request` | tham số từ khóa (mặc định `None`) | HttpRequest \| None | đối tượng HTTP request hoặc `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `activation_blockers(event, check=False, request=request)` trả về `exceptions` không rỗng | Không bật `event.is_public`, không gọi `save()` / `log_action()`, trả về `(exceptions, [])` |
| `exceptions` rỗng | Gán `event.is_public = True`, gọi `event.save()`, gọi `event.log_action("pretalx.event.activate", person=user, orga=True, data={})`, trả về `([], extra_messages)` |
