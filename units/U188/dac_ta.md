### U188 `validate_attendee_signup_settings`
`event/validators/event.py:26-39` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | `None`; không phải dict; dict không có / rỗng `signup_domains`; `signup_domains` không phải list; list tên miền hợp lệ / có tên miền sai |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `None` | Hợp lệ |
| Không phải dict | `ValidationError` mã `not_dict` |
| `signup_domains` không có / rỗng | Hợp lệ |
| `signup_domains` không phải list | `ValidationError` mã `domains_not_list` |
| Có tên miền sai | Lỗi kiểm tra tên miền |
| Còn lại | Hợp lệ |
