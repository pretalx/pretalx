### U076 `update_check`
`common/update_check.py:63-118` · hàm (tác vụ nền) · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `update_check_enabled` | DB (cài đặt toàn cục) | bool | True; False |
| `update_check_id` | DB | str | có; chưa có |
| tham số dòng lệnh | môi trường | list | chứa `runserver` / `devserver`; không |
| số sự kiện, danh sách plugin | DB / môi trường | — | — |
| phản hồi máy chủ cập nhật | mạng | — | lỗi kết nối; mã ≠ 200; 200 với JSON (có / không có bản cập nhật cho pretalx hoặc plugin) |
| `update_check_result` trước đó | DB | dict | trùng / khác kết quả mới |

**Output** (cài đặt toàn cục và email)

| Điều kiện | Kết quả |
|---|---|
| Tắt kiểm tra | Không làm gì |
| Chưa có mã | Tạo mã UUID hex và lưu |
| Chạy server phát triển | Lưu thời điểm; kết quả `{"error": "development"}`; không gửi request |
| Lỗi kết nối | Lưu thời điểm; kết quả `{"error": "unavailable"}` |
| Mã ≠ 200 | Lưu thời điểm; kết quả `{"error": "http_error"}` |
| Mã 200 | Lưu thời điểm; `update_check_result_warning` = có bản cập nhật (pretalx hoặc plugin bất kỳ); kết quả = JSON nhận được |
| Có bản cập nhật và kết quả khác lần trước | Gửi email thông báo cập nhật |
| Luôn luôn (khi gửi) | Payload gồm mã, phiên bản, phiên bản Python, thông tin CSDL, số sự kiện (tổng, công khai), plugin và phiên bản |
