# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-289` (`accept_team_invite`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/team.py`

Dưới đây là đặc tả Input / Output của unit `accept_team_invite` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-289 `accept_team_invite`
`event/domain/team.py:69-83` · hàm · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `invite` | tham số | `TeamInvite` (có `.pk`) | bản ghi còn tồn tại trong CSDL khi khóa `select_for_update`; hoặc đã bị xóa/không tồn tại (`first()` trả về `None`) |
| `user` | tham số (keyword-only) | `User` | đối tượng người dùng hợp lệ được thêm vào nhóm |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `invite` không còn tồn tại (`first() is None`) | Trả về `None`, không thêm thành viên, không lưu team, không ghi log, không xóa invite |
| `invite` tồn tại | Thêm `user` vào `invite.team.members`, gọi `team.save()`, gọi `team.organiser.log_action("pretalx.invite.orga.accept", person=user, orga=True)`, gọi `invite.delete()`, trả về `None` |
