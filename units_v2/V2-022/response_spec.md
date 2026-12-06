# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-022` (`check_access_permissions`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/validators/organiser.py`

Dưới đây là đặc tả Input / Output của unit `check_access_permissions` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-022 `check_access_permissions`
`event/validators/organiser.py:9-74` · hàm · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `organiser` | tham số | `Organiser` | — |
| `exclude_team` | tham số | `Team` hoặc `None` | `None`; nhóm cần giả định đã xóa |
| nhóm có thành viên của tổ chức | DB | list | quyền: sửa nhóm, tạo sự kiện, sửa cài đặt tổ chức, sửa cài đặt sự kiện; phạm vi: tất cả sự kiện / giới hạn |
| sự kiện của tổ chức | DB | list | rỗng; có |

**Output**: list cảnh báo `(mã, thông điệp)`

| Điều kiện | Kết quả |
|---|---|
| Không nhóm nào (có thành viên, trừ `exclude_team`) có quyền sửa nhóm | `ValidationError` "There must be at least one team with the permission to change teams, …" |
| Có sự kiện không nhóm nào truy cập được | `ValidationError` "… Currently, nobody has access to <tên sự kiện>." |
| Không nhóm nào có quyền tạo sự kiện | Cảnh báo `no_can_create_events` |
| Không nhóm nào có quyền sửa cài đặt tổ chức | Cảnh báo `no_can_change_organiser_settings` |
| Mỗi sự kiện mà các nhóm truy cập được đều không có quyền sửa cài đặt sự kiện | Cảnh báo `no_can_change_event_settings` kèm tên sự kiện |
| Không vấn đề | `[]` |
