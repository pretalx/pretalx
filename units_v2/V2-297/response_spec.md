# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-297` (`can_change_event_settings`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/rules.py`

Dưới đây là đặc tả Input / Output của unit `can_change_event_settings` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-297 `can_change_event_settings`
`event/rules.py:20-25` · hàm (`@rules.predicate`) · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User \| None` | `None`; người dùng ẩn danh (`is_anonymous=True`); người dùng đã xác thực (`is_anonymous=False`) có hoặc không có quyền `can_change_event_settings` |
| `obj` | tham số | `Any \| None` | `None`; đối tượng không có thuộc tính `event` hoặc `obj.event` là `None`; đối tượng có `obj.event` hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `obj` là `None` hoặc `getattr(obj, "event", None)` falsy hoặc `user` là `None` hoặc `user.is_anonymous` là `True` | `False` (không gọi `check_team_permission`) |
| `user` đã xác thực và `obj.event` hợp lệ | Trả về kết quả của `check_team_permission(user, event, "can_change_event_settings")` (`True` hoặc `False`) |
