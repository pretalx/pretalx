### U333 `QuestionColumn.apply_custom_ordering`
`common/tables/columns.py:497-507` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `queryset` | tham số | QuerySet | — |
| `is_descending` | tham số | bool | True; False |
| `self.question` | self | `Question` | đối tượng câu hỏi (bài nộp / diễn giả / người review) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Cặp `(queryset, [khóa])`; queryset được thêm annotation `_question_<id>_answer` = câu trả lời của dòng cho câu hỏi này |
| `is_descending` = True | Khóa = `"-_question_<id>_answer"` |
| False | Khóa = `"_question_<id>_answer"` |
