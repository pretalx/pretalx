### U018 `get_mail_context`
`mail/domain/context.py:85-121` · hàm · CC 20

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `safe_extra_context` | tham số | dict hoặc rỗng | rỗng; giá trị kiểu cho phép (có `UrlString`); kiểu không cho phép |
| `**kwargs` | tham số | dict | giá trị `None`; có `submission` không có `slot` (slot của bài có / không có giờ và phòng); có `user` (có / không có tài khoản) |
| placeholder đăng ký | tín hiệu | list | đủ / thiếu ngữ cảnh yêu cầu; cần / không cần tài khoản |

**Output**: `MailContext`

| Điều kiện | Kết quả |
|---|---|
| `safe_extra_context` có giá trị không an toàn | `TypeError` (U242) |
| Luôn luôn | Bỏ tham số `None` |
| Có bài, không có slot, slot của bài có giờ và phòng | Thêm `slot` vào ngữ cảnh |
| Placeholder thiếu ngữ cảnh | Không có trong kết quả |
| Placeholder cần tài khoản, người dùng không có tài khoản | Giá trị = `""` |
| Placeholder đủ ngữ cảnh khác | Được đăng ký để render sau |
| Có `safe_extra_context` | Thêm vào giá trị; `UrlString` đổi thành URL đầy đủ đã đánh dấu an toàn |
