### U295 `SpeakerCreate.form_valid`
`orga/views/speaker.py:81-91` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form có dữ liệu diễn giả | form | bool | có; không |
| tạo diễn giả | — | — | thành công; `SendMailException` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có dữ liệu | Chuyển hướng tới danh sách diễn giả, không tạo |
| Gửi thư lỗi | Hoàn tác; lỗi chung trên form; hiển thị lại form |
| Thành công | "The speaker has been created."; chuyển hướng tới trang diễn giả mới |
