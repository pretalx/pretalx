# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-288` (`speaker_access_events_for_user`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/queries/team.py`

Dưới đây là đặc tả Input / Output của unit `speaker_access_events_for_user` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-288 `speaker_access_events_for_user`
`event/domain/queries/team.py:9-51` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số từ khóa | User | có `user.is_administrator` (`True` / `False`) và `user.teams` (QuerySet/Manager các nhóm của user) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `user.is_administrator` là `True` | Trả về `Event.objects.all()` (toàn bộ sự kiện, không lọc theo team) |
| `user.is_administrator` là `False` | Truy vấn `user.teams.all()`, kết hợp sự kiện mà user có quyền `can_change_submissions` (`all_events=True` theo `organiser_id` hoặc `all_events=False` theo `limit_events`) với sự kiện reviewer (`is_reviewer=True`, `can_change_submissions=False`, `limit_tracks__isnull=True`, `force_hide_speaker_names=False`, `review_phases__is_active=True`, `review_phases__can_see_speaker_names=True`), trả về `Event.objects.filter(...).distinct()` |
