### U355 `expire_stale_mails_periodic`
`mail/receivers.py:13-20` · hàm (receiver định kỳ) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| số thư hết hạn | DB | int | 0; > 0 |
| lần chạy thành công trước | môi trường | — | trong vòng 15 phút; quá 15 phút |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Chạy thành công cách đây < 15 phút | Không chạy |
| Còn lại | Đánh dấu hết hạn các thư xếp hàng quá cũ |
| Có thư bị hết hạn | Ghi log cảnh báo "Expired <n> stale queued mails" |
