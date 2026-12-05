### U169 `QuestionView.get_context_data`
`orga/views/cfp.py:383-413` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ngữ cảnh lớp cha | self | dict | có / không có `form` |
| `self.action` | self | str | `list`; `detail`; khác |
| quyền tạo | self | bool | — |
| `self.object` | self | `Question` hoặc rỗng | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Có `form` | Thêm `formset` (lựa chọn của câu hỏi) |
| `list` | Thêm `tablist` (nhãn theo đối tượng), `tables`; có quyền tạo thì thêm `create_url` |
| Có câu hỏi | Thêm tóm tắt câu trả lời theo phạm vi bài và diễn giả; `grouped_answers_json` |
| Có câu hỏi và `detail` | Thêm `base_search_url`, `filterset`, `filter_table_name` |
