### V2-066 `User.get_permissions_for_event`
`person/models/user.py:334-371` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| bộ nhớ đệm quyền của sự kiện | self | dict | chưa có; có `permissions` |
| là quản trị viên | self | bool | True; False |
| các nhóm của người dùng | DB | list | khác tổ chức; cùng tổ chức (mọi sự kiện / có / không có sự kiện này); reviewer (giới hạn / không giới hạn track); không phải reviewer |

**Output**: `set` quyền

| Điều kiện | Kết quả |
|---|---|
| Đã có trong bộ nhớ đệm | Tập quyền đã lưu |
| Còn lại | Hợp quyền của các nhóm áp dụng cho sự kiện; cộng thêm tạo sự kiện, đổi nhóm, đổi thiết lập tổ chức / sự kiện, đổi bài nếu là quản trị viên (không có quyền review); lưu vào bộ nhớ đệm |
| — Có nhóm reviewer không giới hạn track | Bộ nhớ đệm ghi nhóm reviewer là "tất cả" |
| — Chỉ có nhóm reviewer giới hạn track | Bộ nhớ đệm ghi danh sách các nhóm đó |
