# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-151` (`default_activitylog_object_link`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/log.py`

Dưới đây là đặc tả Input / Output của unit `default_activitylog_object_link` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-151 `default_activitylog_object_link`
`common/log.py:636-642` · hàm (`@receiver(activitylog_object_link)`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | `Event` \| bất kỳ | không sử dụng trong thân hàm |
| `activitylog.content_object` | tham số | đối tượng model \| `None` | falsy (`None`) / truthy |
| `activitylog_object_parts(activitylog)` | hàm cùng module | tuple `(text, url, link_text)` | kết hợp `text` (rỗng / có nội dung), `url` (rỗng/`None` / có URL), `link_text` (rỗng / chỉ khoảng trắng / có nội dung) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `not activitylog.content_object` | Trả về `None` |
| `url` truthy | `url_string = f'<a href="{url}">{link_text}</a>'`; trả về `f"{text} {url_string}".strip()` |
| `url` falsy và (`text` truthy hoặc `link_text.strip()` truthy) | `url_string = link_text`; trả về `f"{text} {url_string}".strip()` |
| `text` falsy, `url` falsy và `link_text.strip()` rỗng | Trả về `None` |
