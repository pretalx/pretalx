### U022 `resolve_log_changes`
`common/log.py:193-251` · hàm · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `activitylog.data` | DB | dict hoặc rỗng | rỗng; không có `changes`; có `changes` |
| `activitylog.content_object` | DB | đối tượng hoặc rỗng | rỗng (đã bị xóa); có |
| mỗi thay đổi `{old, new}` | DB | dict | cả hai rỗng; ít nhất một khác rỗng |
| tên khóa của thay đổi | DB | str | `question-<pk>`; trường thuộc form cài đặt của đối tượng (gồm `locales`, `content_locales`); có dấu `.`; tên trường của model (khóa ngoại, nhiều-nhiều, quan hệ ngược, trường thường); không phải trường của model |
| `activitylog.event` | DB | `Event` hoặc rỗng | có (câu hỏi tồn tại / không); không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có dữ liệu, không có `changes`, hoặc đối tượng đã bị xóa | `None` |
| Thay đổi có `old` và `new` đều rỗng | Bỏ qua khóa đó |
| Còn lại | Dict tên khóa → thông tin hiển thị (bản sao của `{old, new}` cộng các khóa dưới đây) |
| `question-<pk>` và câu hỏi tồn tại trong sự kiện | Thêm `question` và `label` = nội dung câu hỏi |
| `question-<pk>` không tìm được câu hỏi | Không thêm nhãn |
| Trường của form cài đặt | Thêm `form_field`, `label` = nhãn của trường; với `locales` / `content_locales` thêm `choices` = mã → tên ngôn ngữ |
| Khóa có dấu chấm | `label` = phần sau dấu chấm cuối, `_` thành khoảng trắng, viết hoa chữ đầu |
| Trường quan hệ ngược / nhiều-nhiều ngược | `label` = tên số nhiều của model liên quan |
| Trường thường | `field` và `label` = tên hiển thị của trường |
| Khóa ngoại | Thêm `old_display`, `new_display` là đối tượng được tham chiếu |
| Nhiều-nhiều | Thêm `old_display`, `new_display` là danh sách đối tượng được tham chiếu |
| Không phải trường của model | `label` = nhãn bổ sung định sẵn cho khóa, nếu không có thì khóa viết hoa chữ đầu |
