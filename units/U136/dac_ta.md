### U136 `QuestionColumnMixin._load_all_answers`
`common/tables/table.py:77-105` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các dòng của bảng | self | list | rỗng; có |
| các cột câu hỏi | self | list | không có; có |
| câu trả lời | DB | `Answer` | thuộc dòng và câu hỏi của bảng / không |

**Output** (`self._answers_cache`)

| Điều kiện | Kết quả |
|---|---|
| Không có dòng | `{}` |
| Còn lại | Dict 2 tầng: id đối tượng của dòng → (id câu hỏi → câu trả lời); chỉ gồm câu trả lời của các dòng hiện có cho các câu hỏi có cột |
