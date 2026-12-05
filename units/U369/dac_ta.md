### U369 `CfPTextDetail.form_valid`
`orga/views/cfp.py:157-179` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form văn bản CfP | hợp lệ |
| `self.sform` | self | form cài đặt sự kiện | hợp lệ; không hợp lệ (không đạt được qua POST) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form phụ không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Còn lại | Lưu CfP và cài đặt sự kiện trong một transaction; ghi nhật ký `pretalx.cfp.update` và `pretalx.event.update` cho các thay đổi; thông báo đã lưu; chuyển hướng như lớp cha |
