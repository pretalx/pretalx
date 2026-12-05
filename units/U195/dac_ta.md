### U195 `QuestionsForm.save`
`submission/interfaces/forms/question.py:361-389` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission`, `speaker`, `review` | tham số | đối tượng hoặc `None` | `None` (dùng giá trị của form); có (ghi đè cho lần gọi này) |
| dữ liệu đã làm sạch | form | dict | rỗng; có câu hỏi đích bài / diễn giả / reviewer |

**Output**: `None`; câu trả lời được lưu

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi có đích không có đối tượng tương ứng | `ValueError` "Cannot save answer to question <pk>: no <đích> target object available." |
| Còn lại | Lưu câu trả lời cho từng câu hỏi vào đối tượng đích; trường giữ câu trả lời mới |
