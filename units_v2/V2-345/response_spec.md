# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-345` (`TeamMemberDelete.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/organiser.py`

Dưới đây là đặc tả Input / Output của unit `TeamMemberDelete.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-345 `TeamMemberDelete.post`
`orga/views/organiser.py:289-304` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| nhóm, thành viên | self | — | — |
| kiểm tra quyền sau khi xóa (U024) | DB | — | ổn; có cảnh báo; lỗi chặn (`ValidationError`) |
| lỗi CSDL | DB | — | `IntegrityError` |

**Output**: chuyển hướng tới URL quay lại

| Điều kiện | Kết quả |
|---|---|
| Lỗi `ValidationError` / `IntegrityError` | Hoàn tác; thông báo lỗi |
| Thành công | Thành viên bị gỡ khỏi nhóm; "The member was removed from the team."; mỗi cảnh báo quyền thành một thông báo cảnh báo |
