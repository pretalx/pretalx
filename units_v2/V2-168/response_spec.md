# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-168` (`create_team_invite`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/team.py`

Dưới đây là đặc tả Input / Output của unit `create_team_invite` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-168 `create_team_invite`
`event/domain/team.py:58-65` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `team` | tham số keyword-only | `Team` | có `team.members` và `team.invites` (QuerySet hỗ trợ `.filter(email__iexact=...).exists()`) |
| `email` | tham số keyword-only | `str` | đã thuộc `team.members` (không phân biệt hoa/thường); đã có trong `team.invites` (không phân biệt hoa/thường); chưa thuộc cả hai |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `team.members.filter(email__iexact=email).exists()` là `True` | Ném `ValidationError("This user is already a member of the team.")`, không tạo `TeamInvite`, không gửi mail |
| Không là thành viên, nhưng `team.invites.filter(email__iexact=email).exists()` là `True` | Ném `ValidationError("This user has already been invited to the team.")`, không tạo `TeamInvite`, không gửi mail |
| Không thuộc `team.members` và không thuộc `team.invites` | Tạo `TeamInvite(team=team, email=email)`, gọi `send_team_invite(invite)` và trả về `invite` |
