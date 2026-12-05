### U258 `AnswerCreateSerializer.__init__`
`api/serializers/question.py:338-353` · phương thức (khởi tạo) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `context["request"]` | tham số (context) | request hoặc không có | không có request; có request nhưng không có sự kiện; có request và sự kiện |
| `request.user` | request | `User` | quyết định câu hỏi nào được xem |

**Output** (thay đổi trạng thái serializer)

| Điều kiện | Kết quả |
|---|---|
| Không có request, hoặc request không có sự kiện | Giữ nguyên tập lựa chọn mặc định |
| Có request và sự kiện | Giới hạn lựa chọn: `question` là các câu hỏi người dùng được xem; `submission` là bài của sự kiện; `person` là người nộp của sự kiện (kể cả người chưa có bài); `review` là review của sự kiện; `options` là lựa chọn thuộc câu hỏi của sự kiện |
