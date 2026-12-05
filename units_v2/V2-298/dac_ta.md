### V2-298 `validate_team_has_permission`
`event/validators/team.py:17-19` · hàm · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | `dict` (mapping có `.get`) | từ điển chứa các cờ quyền thuộc `TEAM_PERMISSION_FIELDS` (`can_create_events`, `can_change_teams`, `can_change_organiser_settings`, `can_change_event_settings`, `can_change_submissions`, `is_reviewer`): có >= 1 cờ truthy; hoặc không có cờ nào truthy (tất cả `False`, rỗng, hoặc chỉ chứa khóa khác) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có ít nhất 1 trường trong `TEAM_PERMISSION_FIELDS` có giá trị truthy | Không lỗi, trả về `None` |
| Không có trường nào trong `TEAM_PERMISSION_FIELDS` có giá trị truthy | Ném `ValidationError("Please pick at least one permission for this team!")` |
