# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-201` (`event_speaker_urls`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/html_export.py`

Dưới đây là đặc tả Input / Output của unit `event_speaker_urls` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-201 `event_speaker_urls`
`agenda/html_export.py:93-96` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | object | đối tượng có thuộc tính `speakers` là iterable gồm các speaker, mỗi speaker có `urls.public` và `urls.talks_ical` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.speakers` rỗng | Generator không phát sinh phần tử nào (`list(...) == []`) |
| `event.speakers` có ≥ 1 speaker hợp lệ | Generator lần lượt yield `speaker.urls.public` và `speaker.urls.talks_ical` theo thứ tự từng speaker |
| `event.speakers` không iterable (vd `None`) | Ném `TypeError` khi duyệt generator |
| Speaker thiếu thuộc tính `urls` | Ném `AttributeError` khi duyệt generator |
