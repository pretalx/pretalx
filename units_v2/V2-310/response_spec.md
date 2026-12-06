# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-310` (`add_html_below_session_pages`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/receivers.py`

Dưới đây là đặc tả Input / Output của unit `add_html_below_session_pages` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-310 `add_html_below_session_pages`
`orga/receivers.py:36-45` · hàm (receiver) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| văn bản `texts.agenda_session_below` | DB (cài đặt hiển thị của sự kiện) | str hoặc không có | không có / rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có văn bản | HTML đã render Markdown của văn bản |
| Còn lại | `""` |
