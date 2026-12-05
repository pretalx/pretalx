### U316 `AnswerOptionViewSet.get_queryset`
`api/views/question.py:184-194` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi người dùng được xem | DB | tập `Question` | — |
| kiểu câu hỏi | DB | enum | chọn một; chọn nhiều; kiểu khác |
| tham số `expand` | request | — | có / không có `question.tracks`, `question.submission_types` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Queryset các lựa chọn thuộc câu hỏi người dùng được xem, và chỉ của câu hỏi kiểu chọn một hoặc chọn nhiều |
| Có mở rộng | Nạp kèm track / loại bài của câu hỏi; tập bản ghi không đổi |
