### V2-210 `FeedbackWriteSerializer.__init__`
`api/serializers/feedback.py:26-30` · phương thức (khởi tạo) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self (từ context) | `Event` hoặc `None` | có; không |

**Output** (thay đổi trạng thái serializer)

| Điều kiện | Kết quả |
|---|---|
| Có sự kiện | Trường `submission` chỉ nhận bài đã lên lịch của sự kiện; trường `speaker` chỉ nhận diễn giả của sự kiện |
| Không có sự kiện | Giữ nguyên tập lựa chọn mặc định của trường |
