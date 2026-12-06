### V2-218 `AnswerOptionViewSet.perform_destroy`
`api/views/question.py:201-208` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `AnswerOption` (object) | chưa được sử dụng trong câu trả lời nào (`instance.answers.exists() == False`); đã được sử dụng trong câu trả lời (`instance.answers.exists() == True`) |

**Output**: kết quả của `super().perform_destroy(instance)` hoặc ném `rest_framework.exceptions.ValidationError`

| Điều kiện | Kết quả |
|---|---|
| `instance.answers.exists()` là `True` | Ném `exceptions.ValidationError("You cannot delete an option object that has been used in answers.")`, không xóa log và không gọi `super().perform_destroy` |
| `instance.answers.exists()` là `False` | Mở `transaction.atomic()`, gọi `instance.logged_actions().delete()` và trả về kết quả `super().perform_destroy(instance)` |
