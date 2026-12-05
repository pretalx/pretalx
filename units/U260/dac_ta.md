### U260 `QuestionViewSet.icon`
`api/views/question.py:135-146` · phương thức (action) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi theo URL | DB | `Question` | — |
| `question.show_icon` | DB | bool | True; False |
| `question.icon` | DB | str | có trong bộ biểu tượng nền tảng; không có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `show_icon` = False, hoặc biểu tượng không có trong bộ biểu tượng | HTTP 404 |
| Còn lại | HTTP 200, nội dung SVG của biểu tượng, `Content-Type: image/svg+xml` |
