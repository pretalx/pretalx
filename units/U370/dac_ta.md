### U370 `QuestionView.target_tables`
`orga/views/cfp.py:249-251` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.list_target_slugs` | self | list str | rỗng; một hay nhiều đối tượng câu hỏi |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Dict slug → bảng câu hỏi của đối tượng đó (rỗng nếu danh sách rỗng) |
