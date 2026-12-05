### U012 `bulk_create_drafts`
`mail/domain/queue.py:62-151` · hàm · CC 24

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template` | tham số | `MailTemplate` | — |
| `recipients` | tham số | list dict | rỗng; mỗi phần tử có `speaker_id` hoặc `user_id`, có / không có `submission_id`, `slot_id` |
| diễn giả, bài, slot | DB | — | thuộc sự kiện của mẫu / không tìm thấy |
| render mẫu | — | — | thành công; `SendMailException` |
| `progress` | tham số | hàm hoặc `None` | — |

**Output**: `(danh sách thư đã lưu, số lần render lỗi)`

| Điều kiện | Kết quả |
|---|---|
| Có `progress` | Gọi `progress(i, tổng)` cho mỗi người nhận |
| Không tìm được diễn giả | Bỏ qua người nhận |
| Ngôn ngữ thư | Ngôn ngữ của diễn giả, hoặc ngôn ngữ email của bài nếu có bài |
| Render lỗi | Tăng số lỗi, bỏ qua |
| Nhiều người nhận cùng (diễn giả, tiêu đề, nội dung) | Gộp thành 1 thư, gắn mọi bài liên quan |
| Luôn luôn | Lưu các thư nháp trong một transaction (U077); chỉ thư được lưu nằm trong kết quả |
