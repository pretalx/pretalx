### U289 `QuestionView.get_generic_title`
`orga/views/cfp.py:279-287` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `Question` hoặc `None` | có; `None` |
| `self.action` | self | str | `create`; khác |

**Output** (đã dịch)

| Điều kiện | Kết quả |
|---|---|
| Có `instance` | "Custom field “<câu hỏi>”" |
| `create` | "New custom field" |
| Còn lại | "Custom fields" |
