# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-287` (`create_organiser_with_team`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/organiser.py`

Dưới đây là đặc tả Input / Output của unit `create_organiser_with_team` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-287 `create_organiser_with_team`
`event/domain/organiser.py:13-26` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số từ khóa | str | tên tổ chức hợp lệ (không rỗng) |
| `slug` | tham số từ khóa | str | mã slug tổ chức hợp lệ |
| `users` | tham số từ khóa (mặc định `None`) | Iterable[User] \| None | danh sách 0, 1 hoặc nhiều user; hoặc `None` (mặc định) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `name`, `slug` hợp lệ, `users` là iterable (0, 1 hoặc nhiều user) | Tạo `Organiser(name=name, slug=slug)`, gọi `full_clean()` & `save()`, tạo `Team` tên `f"Team {name}"` với 3 quyền `can_create_events=True`, `can_change_teams=True`, `can_change_organiser_settings=True`, thêm từng user trong `users` vào `team.members`, trả về `(organiser, team)` |
| `users` là `None` (mặc định) | Theo chữ ký mặc định `users=None`, mong đợi tạo organiser & team với 0 thành viên (lưu ý: mã hiện tại lặp trực tiếp `for user in users:` gây `TypeError` — nghi lỗi) |
