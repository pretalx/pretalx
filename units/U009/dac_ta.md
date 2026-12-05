### U009 `SubmitWizard.dispatch`
`cfp/views/wizard.py:50-112` · phương thức · CC 25

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?access_code=` | request (GET) | str | không có; mã có thật và còn hiệu lực; mã không tồn tại hoặc hết hiệu lực |
| CfP mở không cần mã | cấu hình | bool | True; False |
| giới hạn số bài của người dùng | DB | — | chưa đạt; đã đạt |
| `kwargs["step"]` | URL | str | định danh một bước áp dụng được; bước không áp dụng được hoặc không tồn tại |
| `request.method` | request | str | GET; POST; khác |
| `POST["action"]` | request | str | `"draft"`; khác |
| `?draft=` | request (GET) | str | `"1"` (chỉ có ý nghĩa ở bước `user`); khác |
| bước hiện tại đã hoàn thành | session | bool | dữ liệu bước hợp lệ; chưa |
| còn bước áp dụng được phía sau | cấu hình | bool | có; không (bước cuối) |

**Output** (xét theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| Không có mã hợp lệ và CfP không mở cho người không có mã | Thông báo "Proposals are closed"; chuyển về trang bắt đầu CfP |
| Người dùng đã đạt giới hạn số bài | Thông báo lỗi giới hạn; chuyển về danh sách bài của người dùng |
| Bước trên URL không nằm trong các bước áp dụng được (và bước cuối của flow là bước áp dụng được) | `Http404` |
| POST, lưu nháp (`action=draft`, hoặc bước `user` có `?draft=1`), bước chưa hoàn thành | Trang của bước kèm lỗi form |
| POST, lưu nháp, bước đã hoàn thành | Hoàn tất ở chế độ nháp (U040) với các bước đứng trước, bước hiện tại và bước `user` |
| GET, hoặc còn bước phía sau, hoặc bước chưa hoàn thành | Phản hồi của bước (trang form hoặc chuyển sang bước sau) |
| POST ở bước cuối, đã hoàn thành | Hoàn tất nộp bài (U040) |
| Có mã hợp lệ | Mã được gắn vào `request.access_code` cho các bước dùng |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.
- Ghi chú: nếu bước trên URL không áp dụng được và bước cuối của flow cũng không áp dụng được, không có 404 và bước cuối được dùng để xử lý request.
