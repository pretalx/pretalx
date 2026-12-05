### U126 `SpeakerSerializer.get_answers`
`api/serializers/speaker.py:66-79` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | hồ sơ diễn giả | có các câu trả lời đã nạp sẵn |
| `context["questions"]` | self (context) | list `Question` | không có / rỗng; có câu hỏi dành cho diễn giả; chỉ có câu hỏi dành cho đối tượng khác |
| tham số `expand` có `answers` | request | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có câu hỏi trong context | `[]` |
| Không mở rộng `answers` | Danh sách pk các câu trả lời của diễn giả cho câu hỏi dành cho diễn giả (có trong context), sắp theo vị trí câu hỏi |
| Có mở rộng `answers` | Dữ liệu serialize đầy đủ của cùng tập câu trả lời đó, cùng thứ tự |
