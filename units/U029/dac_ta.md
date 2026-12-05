### U029 `SubmissionsEditView.form_valid`
`cfp/views/user.py:581-630` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form bài đã hợp lệ | có / không có thay đổi |
| `self.formset` | self | formset tài nguyên hoặc rỗng | không có; có và hợp lệ; có và không hợp lệ |
| `self.qform` | self | form câu hỏi | có / không có thay đổi |
| trạng thái bài | DB | enum | nháp; trạng thái khác |
| `POST["action"]` | request | str, mặc định `"submit"` | `"dedraft"`; giá trị khác |
| `self.submission_limit_message` | self | str hoặc rỗng | đã đạt giới hạn số bài; chưa |
| mã truy cập của bài | DB | mã hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Formset có và không hợp lệ | Hiển thị lại trang, không lưu gì |
| Các trường hợp còn lại | Lưu bài, câu trả lời và tài nguyên |
| Bài không phải nháp và có thay đổi ở bài, câu trả lời hoặc tài nguyên | Áp các thay đổi trường; ghi nhật ký `pretalx.submission.update` với dữ liệu cũ và mới; thông báo "đã lưu"; chuyển về trang bài của người dùng |
| Bài là nháp, `action` = `"dedraft"`, đã đạt giới hạn số bài | Thông báo "đã lưu" và thông báo lỗi giới hạn; chuyển về trang bài |
| Bài là nháp, `action` = `"dedraft"`, chưa đạt giới hạn | Chuyển tới trang nộp lại bài (`cfp:event.cfp.restart`), kèm `?access_code=<mã>` nếu bài có mã truy cập |
| Còn lại | Thông báo "đã lưu"; chuyển về trang bài của người dùng |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.
