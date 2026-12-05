### U148 `SpeakerView.get_context_data`
`agenda/views/speaker.py:72-98` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu trả lời công khai của diễn giả | DB | list `Answer` | rỗng; có câu trả lời |
| `answer.question.variant` | DB | enum | thuộc nhóm trả lời ngắn; nhóm khác |
| `answer.question.show_icon` | DB | bool | True; False |
| `self.speaker.avatar_url` | DB | str | rỗng; có ảnh |
| `event.cfp.request_avatar` | cấu hình | bool | True; False |
| `request.user` | request | `User` | — |

**Output** (các khóa thêm vào dict ngữ cảnh)

| Điều kiện | Kết quả |
|---|---|
| Câu trả lời thuộc nhóm ngắn và câu hỏi bật biểu tượng | Vào `icon_answers` |
| Câu trả lời thuộc nhóm ngắn, không bật biểu tượng | Vào `short_answers` |
| Câu trả lời thuộc nhóm khác | Vào `long_answers` |
| Có ảnh và CfP bật ảnh đại diện | `show_avatar` truthy, ngược lại falsy |
| `show_avatar` truthy, hoặc có `short_answers`, hoặc có `icon_answers` | `show_sidebar` truthy, ngược lại falsy |
| Luôn luôn | `signed_up_codes` = mã các bài mà người dùng đã đăng ký tham dự |
