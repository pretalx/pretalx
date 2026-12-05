### U212 `user_teams_in_organiser`
`event/domain/queries/team.py:54-67` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user.cached_teams` | tham số | list `Team` | rỗng; nhóm thuộc tổ chức khác; thuộc tổ chức |
| `organiser` | tham số | `Organiser` | — |
| `**filters` | tham số | dict trường → giá trị | rỗng; khớp; không khớp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | List các nhóm của người dùng thuộc `organiser` và khớp mọi điều kiện trong `filters` (không có `filters` thì chỉ lọc theo tổ chức) |
