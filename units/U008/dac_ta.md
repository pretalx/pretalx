### U008 `SubmissionContent.form_valid`
`orga/views/submission.py:674-746` · phương thức · CC 26

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form bài | bài mới; bài đã có (có / không thay đổi) |
| form diễn giả mới | self | form hoặc `None` | không có; hợp lệ (có / không có dữ liệu diễn giả); không hợp lệ |
| form câu hỏi | self | form | hợp lệ (có / không thay đổi); không hợp lệ |
| formset tài nguyên | self | formset hoặc `None` | không có; hợp lệ (có / không thay đổi); không hợp lệ |
| thông tin lịch của form | form | dict hoặc `None` | có; không |
| tạo bài | — | — | thành công; `SubmissionError` |
| thêm diễn giả | — | — | thành công; `SendMailException` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form diễn giả không hợp lệ | Hiển thị lại form |
| Form câu hỏi không hợp lệ | Thông báo lỗi lưu; hiển thị lại trang |
| Bài đã có, formset không hợp lệ | Thông báo lỗi lưu; hiển thị lại trang |
| Bài mới, tạo lỗi | Thông báo lỗi; hiển thị lại form; không lưu gì thêm |
| Bài mới, thành công | Tạo bài (kèm tag); chuyển hướng tới trang thành công |
| — Có dữ liệu diễn giả | Thêm diễn giả vào bài; lỗi gửi thư thì báo lỗi nhưng vẫn tiếp tục |
| Bài đã có | Lưu bài; lưu formset tài nguyên nếu có |
| — Có thay đổi ở form / câu trả lời / formset | Ghi nhật ký `pretalx.submission.update` kèm dữ liệu cũ và mới |
| Luôn luôn (khi lưu thành công) | Có thông tin lịch thì đặt slot trong lịch nháp; lưu câu trả lời; có thông báo theo hành động thì báo thành công |
