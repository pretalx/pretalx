# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-332` (`EventDashboardView.reviews_missing`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/dashboard.py`

Dưới đây là đặc tả Input / Output của unit `EventDashboardView.reviews_missing` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-332 `EventDashboardView.reviews_missing`
`orga/views/dashboard.py:195-203` · thuộc tính (`@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.user` | thuộc tính `self.request` | `User` | người dùng thuộc ít nhất 1 reviewer team trong event; người dùng không thuộc reviewer team nào |
| `self.request.event` | thuộc tính `self.request` | `Event` | sự kiện có 0 hoặc nhiều bài chưa được user review |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `user_reviewer_teams_in_event(user, event)` rỗng (không phải reviewer) | Trả về `0` (không gọi `unreviewed_submissions_for_user`) |
| `user_reviewer_teams_in_event(user, event)` không rỗng (là reviewer) | Trả về `unreviewed_submissions_for_user(event, user).count()` (số nguyên `>= 0`) |
