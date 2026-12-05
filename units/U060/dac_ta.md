### U060 `AnswerViewSet.perform_create`
`api/views/question.py:284-323` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question` | tham số (`validated_data`) | `Question` | kiểu chọn một; chọn nhiều; file; kiểu khác |
| `submission`, `speaker`, `review` | tham số | đối tượng hoặc `None` | đối tượng đích là cái đầu tiên có giá trị theo thứ tự này |
| `options` | tham số | list | rỗng; ≥ 1 phần tử |
| `answer_file`, `answer` | tham số | file / str | có; không |
| câu trả lời hiện có | DB | `Answer` hoặc `None` | chưa có; có, cùng giá trị; có, khác giá trị |
| `request.user` | request | `User` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi chọn một | Giá trị lưu là lựa chọn đầu tiên, hoặc rỗng nếu không có |
| Câu hỏi chọn nhiều | Giá trị lưu là toàn bộ danh sách lựa chọn |
| Câu hỏi kiểu file | Giá trị lưu là `answer_file`, nếu không có thì `answer` |
| Kiểu khác | Giá trị lưu là `answer` |
| Luôn luôn | Câu trả lời được tạo mới hoặc cập nhật trong DB, và được gán vào `serializer.instance` |
| Chưa có câu trả lời cũ | Ghi nhật ký `.update` (người thực hiện, `orga=True`) với dữ liệu mới `{"question-<pk>": giá trị mới}`, không có dữ liệu cũ |
| Có câu trả lời cũ và giá trị thay đổi | Ghi nhật ký `.update` có cả dữ liệu cũ và mới |
| Có câu trả lời cũ và giá trị không đổi | Không ghi nhật ký |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.
