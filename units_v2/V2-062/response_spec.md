# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-062` (`apply_plugin_changes`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/plugins.py`

Dưới đây là đặc tả Input / Output của unit `apply_plugin_changes` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-062 `apply_plugin_changes`
`event/domain/plugins.py:7-23` · hàm · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | Event | có `plugin_list` (rỗng; có plugin khả dụng; có plugin không còn trong `get_all_plugins`), `plugins`, `save(update_fields=["plugins"])` |
| `modules` | tham số | Iterable[str] | giống tập plugin đang bật; thêm plugin khả dụng (có/không có hook `installed`); bỏ plugin đang bật (khả dụng có/không có hook `uninstalled`, hoặc không khả dụng); chứa tên module không hợp lệ (bị lọc bỏ) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tập `target` (sau khi lọc theo `available \| plugins_active`) bằng `plugins_active` | Trả về `None`, không gọi hook, không gọi `event.save()` |
| Có plugin mới trong `target - plugins_active` | Gọi `app.installed(event)` nếu app có thuộc tính `installed` |
| Có plugin bị gỡ trong `plugins_active - target` | Gọi `app.uninstalled(event)` nếu plugin còn trong `available` và app có thuộc tính `uninstalled` |
| Có thay đổi (`target != plugins_active`) | Gán `event.plugins = ",".join(target)` và gọi `event.save(update_fields=["plugins"])` |
