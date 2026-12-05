### V2-290 `remove_team_member`
`event/domain/team.py:98-114` · hàm · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `team` | tham số (keyword-only) | `Team` | đối tượng nhóm hợp lệ có `members`, `log_action`, `events` |
| `member` | tham số (keyword-only) | `User` | thành viên bị xóa có `code`, `get_display_name()`, `email` và `api_tokens.active().filter(...)` chứa 0, 1 hoặc nhiều token |
| `actor` | tham số (keyword-only) | `User` | người thực hiện thao tác xóa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp hợp lệ | Xóa `member` khỏi `team.members`, ghi log `"pretalx.team.remove_member"` với `person=actor`, `orga=True`, `data={"code": ..., "name": ..., "email": ...}` |
| Có 0 API token khớp bộ lọc | Không gọi `update_token_events`, trả về `None` |
| Có >= 1 API token khớp bộ lọc | Gọi `update_token_events(token)` cho từng token khớp trong ngữ cảnh `scopes_disabled()`, trả về `None` |
