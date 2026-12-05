### U307 `_build_boolean`
`submission/interfaces/forms/question.py:70-78` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question.required` | tham số | bool | True; False |
| `initial` | tham số | str hoặc rỗng | rỗng; `"True"`; khác |
| `question.default_answer` | tham số | — | rỗng; có |

**Output**: `BooleanField`

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi bắt buộc | Ô đánh dấu có thuộc tính `required` |
| Có `initial` | Giá trị đầu = (`initial == "True"`) |
| Không | Giá trị đầu = có câu trả lời mặc định hay không |
