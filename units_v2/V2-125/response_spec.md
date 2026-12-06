# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-125` (`copy_slot`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/domain/slot.py`

Dưới đây là đặc tả Input / Output của unit `copy_slot` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-125 `copy_slot`
`schedule/domain/slot.py:66-75` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `slot` | tham số | đối tượng có `_meta.fields` | `_meta.fields` rỗng; chỉ gồm `"id"`/`"schedule"`; gồm các trường dữ liệu thường kèm hoặc không kèm `"id"`/`"schedule"` |
| `schedule` | tham số keyword-only | đối tượng `Schedule` | lịch đích gán cho `TalkSlot(schedule=schedule)` |
| `save` | tham số keyword-only | `bool` | `True` (mặc định — gọi `new_slot.save()`); `False` (không gọi `new_slot.save()`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `save=True` | Trả về `new_slot` thuộc `schedule`, sao chép mọi trường `field.attname` của `slot` trừ `"id"` và `"schedule"`, và gọi `new_slot.save()` |
| `save=False` | Trả về `new_slot` với các trường đã sao chép như trên nhưng KHÔNG gọi `new_slot.save()` |
