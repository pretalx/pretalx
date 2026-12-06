# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-106` (`get_all_plugins`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/plugins.py`

Dưới đây là đặc tả Input / Output của unit `get_all_plugins` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-106 `get_all_plugins`
`common/plugins.py:23-43` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | Event \| None | `None` (mặc định) hoặc đối tượng `event` |
| `apps.get_app_configs()` | Django app registry | list of AppConfig | 0, 1 hoặc nhiều app; mỗi app có hoặc không có `PretalxPluginMeta`, có hoặc không có phương thức `is_available(event)` |
| `settings.HIGHLIGHTED_PLUGINS` | cấu hình Django | iterable[str] | danh sách tên module plugin được đánh dấu nổi bật |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có app nào hoặc không có app có `PretalxPluginMeta` | Trả về `[]` |
| App có `PretalxPluginMeta` | Gán `meta.module = app.name`, `meta.app = app`, `meta.highlighted = (meta.module in HIGHLIGHTED_PLUGINS)` |
| `event` khác `None`, app có `is_available` và `app.is_available(event)` là `False` | Bỏ qua plugin này |
| Các plugin được giữ lại | Trả về danh sách đã sắp xếp theo `plugin_sort_key` (ưu tiên `highlighted=True` trước, sau đó theo `name` không phân biệt hoa thường bỏ tiền tố `"pretalx "`) |
