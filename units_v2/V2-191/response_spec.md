# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-191` (`TalkSlot.id_suffix`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/models/slot.py`

Dưới đây là đặc tả Input / Output của unit `TalkSlot.id_suffix` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-191 `TalkSlot.id_suffix`
`schedule/models/slot.py:220-230` · thuộc tính (`@cached_property`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event.get_feature_flag("present_multiple_times")` | trạng thái `self.event` | `bool` | `False` (tắt cờ); `True` (bật cờ trình bày nhiều lần) |
| `self.submission_id`, `self.schedule_id` | thuộc tính `self` | `int` | dùng để truy vấn `TalkSlot.objects.filter(submission_id=..., schedule_id=...).order_by("start")` |
| `all_slots` | kết quả truy vấn DB | `list[TalkSlot]` | 1 slot (chính `self`); ≥ 2 slot chứa `self` ở chỉ số `i`; 0 slot hoặc không chứa `self` (bất thường) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.event.get_feature_flag("present_multiple_times")` là `False` | `""` (không truy vấn DB) |
| Cờ bật và `len(all_slots) == 1` | `""` |
| Cờ bật và `len(all_slots) >= 2`, `self` ở chỉ số `i` trong `all_slots` | `f"-{i}"` (ví dụ `"-0"`, `"-1"`) |
| Cờ bật và `self` không có trong `all_slots` (ví dụ `all_slots` rỗng) | Ném `ValueError` từ `list.index(self)` |
