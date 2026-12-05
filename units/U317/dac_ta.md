### U317 `AnswerOptionViewSet.get_unversioned_serializer_class`
`api/views/question.py:196-199` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | self | str | `"create"`; hành động khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `action == "create"` | `AnswerOptionCreateSerializer` |
| Còn lại | Serializer mặc định của view |
