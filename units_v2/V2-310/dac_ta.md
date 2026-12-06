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
