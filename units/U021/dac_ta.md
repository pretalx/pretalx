### U021 `ApiPermission._has_permission`
`api/permissions.py:29-85` · phương thức · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.auth` (token) | request | `UserApiToken` hoặc `None` | có token; không có |
| `request.event` | request | `Event` hoặc `None` | có; không |
| `request.organiser` | request | `Organiser` hoặc `None` | có; không |
| `token.all_events`, `token.limit_events` | DB | bool, tập sự kiện | token dùng cho mọi sự kiện; chỉ một số sự kiện (có / không chứa sự kiện đang truy cập) |
| vai trò người dùng | DB | — | chỉ là reviewer và không được xem tên diễn giả; trường hợp khác |
| các sự kiện của tổ chức | DB | tập sự kiện | không có sự kiện; token bao phủ hết; còn sự kiện chưa bao phủ |
| `view.endpoint`, `view.action` | self (view) | str | có / không có endpoint; hành động (`log` được coi như `retrieve`) |
| quyền endpoint của token | DB | bool | có; không |
| `view.detail`, `obj` | tham số | bool, đối tượng | endpoint chi tiết chưa có đối tượng; trường hợp khác |
| `view.permission_map` | self (view) | dict hoặc rỗng | có quyền cho hành động; không có (dùng quyền mặc định của model) |
| quyền người dùng | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có token, có sự kiện, token không dùng cho mọi sự kiện và không chứa sự kiện này | `False` |
| Có token, có sự kiện, người dùng chỉ là reviewer và không được xem tên diễn giả | `False` |
| Có token, không có sự kiện, có tổ chức, token không dùng cho mọi sự kiện, và (tổ chức chưa có sự kiện, hoặc còn sự kiện token chưa bao phủ) | `False` |
| Có token, view có endpoint, token không có quyền với endpoint và hành động này | `False` |
| Endpoint chi tiết nhưng chưa có đối tượng | `True` (DRF sẽ kiểm tra lại khi có đối tượng) |
| Còn lại | Kết quả `user.has_perm(quyền cần thiết, đối tượng quyền)`. Quyền cần thiết lấy từ `permission_map` của view, nếu không có thì lấy quyền mặc định của model theo hành động |
