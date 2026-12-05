### U026 `InfoStep.done`
`cfp/flow/steps.py:218-287` · phương thức · CC 18

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| dữ liệu bước thông tin | session | dữ liệu form đã lưu | — |
| `draft` | tham số | bool, mặc định False | True (lưu nháp); False (nộp) |
| `request.access_code` | request | mã truy cập hoặc `None` | có; không |
| bài trong form | DB | `Submission` | bài mới; bài đã có ở trạng thái nháp; bài đã có ở trạng thái khác |
| `additional_speaker` | session | list email | rỗng; có email |
| `tags` | session | list tag | rỗng; có tag |
| tài nguyên đính kèm | session | formset | tính năng tài nguyên tắt; bật, formset hợp lệ (mỗi form: xóa / sửa / không đổi); formset không hợp lệ |
| trạng thái xác minh email | DB | enum | chưa xác minh; trạng thái khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có mã truy cập | Gắn mã vào bài (chưa tính là đã dùng mã) |
| Bài mới, `draft` = True | Tạo bài ở trạng thái nháp, người dùng hiện tại là diễn giả, gửi lời mời cho `additional_speaker`, không gửi thư xác nhận nộp bài |
| Bài mới, `draft` = False | Tạo bài ở trạng thái đã nộp, gửi lời mời và thư xác nhận nộp bài |
| Bài đã có ở trạng thái nháp, `draft` = False | Lưu thay đổi và chuyển nháp thành bài đã nộp |
| Bài đã có, trường hợp khác | Lưu thay đổi, gửi lời mời cho các email mới |
| Tài nguyên bật và formset hợp lệ | Xóa tài nguyên được đánh dấu xóa (nếu đã lưu); lưu tài nguyên có thay đổi và gắn vào bài |
| Email chưa xác minh, `draft` = True | Thông báo "Your draft has been saved. Confirm your email address to continue." |
| Email chưa xác minh, `draft` = False | Thông báo "Congratulations, you've submitted your proposal! Confirm your email address to continue." |
| Email đã xác minh, `draft` = True | Thông báo "Your draft was saved. You can continue to edit it as long as the CfP is open." |
| Email đã xác minh, `draft` = False | Thông báo "Congratulations, you've submitted your proposal! You can continue to make changes …" |
| Luôn luôn | `request.submission` được gán bằng bài vừa lưu |
