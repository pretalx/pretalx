### V2-341 `ComposeTeamsMail.form_valid`
`orga/views/mails.py:600-607` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.POST.get("action")` | trạng thái `self.request` | `str \| None` | `"preview"`; giá trị khác (vd `"send"`, `""`) hoặc không có (`None`) |
| `form` | tham số | Form hợp lệ | có `form.save()` trả về danh sách/tập email đã gửi (`len(sent) >= 0`) |
| `self.get_success_url()` | phương thức của `self` | `str` | đường dẫn URL chuyển hướng sau khi gửi email |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.request.POST.get("action") == "preview"` | Gọi và trả về kết quả `super().form_valid(form)`; không gọi `form.save()`, không thêm thông báo thành công |
| `self.request.POST.get("action") != "preview"` | Gọi `sent = form.save()`, gọi `messages.success(self.request, _("{count} emails have been sent.").format(count=len(sent)))`, trả về `redirect(self.get_success_url())` |
