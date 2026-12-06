# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-129` (`TalkView.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/talk.py`

Dưới đây là đặc tả Input / Output của unit `TalkView.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-129 `TalkView.get_context_data`
`agenda/views/talk.py:110-125` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `kwargs` | tham số | `dict` | Tham số context truyền lên `super().get_context_data(**kwargs)` |
| `self.submission` | thuộc tính `self` | `Submission` | Đối tượng bài nói có `sorted_speakers` |
| `self.request.event.current_schedule` / `wip_schedule` | trạng thái `self.request` | `Schedule \| None` | Có `current_schedule` hoặc fallback sang `wip_schedule` |
| `self.request.user.has_perm("schedule.view_schedule", schedule)` | trạng thái `self.request` | `bool` | `True` (có quyền xem lịch) hoặc `False` (không có quyền) |
| `self.scheduling_information_visible` | thuộc tính `self` | `bool` | `True` (hiển thị chi tiết slot) hoặc `False` (ẩn chi tiết slot) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `has_perm("schedule.view_schedule", schedule)` là `False` | Trả về `ctx` từ lớp cha kèm `ctx["speakers"] = self.submission.sorted_speakers`, không thêm `talk_slots` và không gọi `get_slot_context` |
| `has_perm` là `True` và `scheduling_information_visible` là `False` | `ctx` có thêm `talk_slots` (các slot của `self.submission` có phòng, sắp xếp theo `start`), không gọi `get_slot_context` |
| `has_perm` là `True` và `scheduling_information_visible` là `True` | `ctx` có `speakers`, `talk_slots` và được gộp thêm kết quả từ `self.get_slot_context(list(talk_slots))` |
