# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-372` (`update_unreleased_schedule_changes`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/domain/changes.py`

Dưới đây là đặc tả Input / Output của unit `update_unreleased_schedule_changes` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-372 `update_unreleased_schedule_changes`
`schedule/domain/changes.py:346-351` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | Event | đối tượng sự kiện có `wip_schedule` và `cache.set(key, value, timeout)`; hoặc `None` |
| `value` | tham số (mặc định `None`) | bool \| None | `None` (tự tính lại từ `wip_schedule`); `True` hoặc `False` (ghi trực tiếp vào cache) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value is None` | Gọi `invalidate_cached_schedule_changes(event.wip_schedule)`, tính `value = _get_boolean_changes(event.wip_schedule)`, rồi gọi `event.cache.set("has_unreleased_schedule_changes", value, 86400)` |
| `value is not None` (`True` hoặc `False`) | Không gọi `invalidate_cached_schedule_changes` và `_get_boolean_changes`; gọi thẳng `event.cache.set("has_unreleased_schedule_changes", value, 86400)` |
| `event is None` | Ném `AttributeError` |
