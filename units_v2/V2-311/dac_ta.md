### V2-311 `can_view_speaker_names`
`orga/rules.py:7-18` · hàm (predicate) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| nhóm review của người dùng trong sự kiện | DB | list `Team` | rỗng; mọi nhóm ép ẩn tên diễn giả; có nhóm không ép |
| giai đoạn review đang bật | DB | `ReviewPhase` hoặc rỗng | không có; cho xem tên; không cho xem tên |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có nhóm review và mọi nhóm đều ép ẩn tên | `False` |
| Có giai đoạn review đang bật cho phép xem tên | `True` |
| Còn lại | `False` |
