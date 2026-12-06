# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-070` (`PretalxSerializer.get_extra_flex_field`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/mixins.py`

Dưới đây là đặc tả Input / Output của unit `PretalxSerializer.get_extra_flex_field` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-070 `PretalxSerializer.get_extra_flex_field`
`api/serializers/mixins.py:139-155` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `extra_field` | tham số | str | có trong `self.extra_flex_field_config["expand"][0]`; không có trong danh sách mở rộng |
| `self._extra_flex_field_serializers` | thuộc tính `self` | dict[str, Serializer] | đã chứa cache cho `extra_field`; chưa chứa |
| `self.extra_flex_field_config` | thuộc tính `self` | dict[str, tuple] | chứa khóa `"expand"` (và có thể thêm `"fields"`, `"omit"`, …) với `value[1]` rỗng hoặc chứa cấu hình con cho `extra_field` |
| `self.Meta.extra_expandable_fields` | thuộc tính `self` | dict[str, tuple] | ánh xạ `extra_field -> (klass, settings)` |
| `self.context` | thuộc tính `self` | dict | ngữ cảnh serializer |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `extra_field` không thuộc `self.extra_flex_field_config["expand"][0]` | Trả về `None` |
| `extra_field` đã có trong `self._extra_flex_field_serializers` | Trả về lại serializer đã cache (không khởi tạo mới) |
| `extra_field` chưa được cache | Sao chép `settings` từ `Meta.extra_expandable_fields[extra_field]`, bổ sung `context`, `parent=self`, gộp các mục `value[1][extra_field]` từ `extra_flex_field_config`, khởi tạo serializer, lưu vào `_extra_flex_field_serializers[extra_field]` và trả về |
