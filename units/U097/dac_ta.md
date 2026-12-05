### U097 `MailDetailForm.save`
`mail/interfaces/forms/queued_mail.py:48-76` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| trường thay đổi | form | list | không đổi; đổi `text`; đổi `to` |
| `to` mới | form | str phẩy ngăn cách | rỗng; có địa chỉ trùng email diễn giả của sự kiện; địa chỉ lạ; trùng lặp / khác hoa thường / khoảng trắng |

**Output**: thư đã lưu

| Điều kiện | Kết quả |
|---|---|
| Đổi `text` | Xóa bản HTML đã lưu (`text_html` = `None`) trước khi lưu |
| Luôn luôn | Lưu thư |
| Đổi `to` | Địa chỉ chuẩn hóa (bỏ khoảng trắng, chữ thường, bỏ trùng); địa chỉ khớp diễn giả → thêm diễn giả vào người nhận và bỏ khỏi `to`; `to` = các địa chỉ còn lại (hoặc `""`); lưu lại |
