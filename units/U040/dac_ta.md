### U040 `SubmitWizard.done`
`cfp/views/wizard.py:114-161` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `draft` | tham số | bool, mặc định False | True; False |
| `steps` | tham số | list bước hoặc `None` | `None` (dùng mọi bước của flow); danh sách cụ thể |
| mã bài trong session | session | str hoặc rỗng | không có; trỏ tới bài đã nộp (không phải nháp) của người dùng; trường hợp khác |
| `request.user` | request | `User` | đã đăng nhập; vô danh |
| trạng thái hoàn thành của từng bước | session | bool | mọi bước áp dụng được đã hoàn thành; có bước chưa |
| khóa chống nộp đồng thời | cache | — | chưa có; đã có (đang có lượt nộp khác) |
| giới hạn số bài | DB | — | chưa đạt; đã đạt |
| lỗi khi lưu | — | — | không lỗi; có ngoại lệ |

**Output** (xét theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| Session có mã của bài người dùng đã nộp | Chuyển về danh sách bài, không lưu gì (tránh nộp trùng) |
| Có bước áp dụng được chưa hoàn thành | Chuyển tới bước đó, kèm `?draft=1` nếu đang lưu nháp |
| Không phải nháp và khóa nộp đang bị giữ | Chuyển về danh sách bài, không lưu gì |
| Không phải nháp và người dùng đã đạt giới hạn số bài | Thông báo lỗi giới hạn; bài được lưu ở dạng nháp |
| Có ngoại lệ khi lưu | Giải phóng khóa và ném lại ngoại lệ |
| Còn lại | Lưu dữ liệu của bước `user` trước, rồi của các bước còn lại; ghi mã bài vào session; chuyển về danh sách bài |

**Tùy chọn**
- Khóa chống nộp đồng thời có thời hạn 60 giây và chỉ đặt khi không phải nháp.
