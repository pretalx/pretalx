# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-132` (`PretalxSerializer.get_with_fallback`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/mixins.py`

Dưới đây là đặc tả Input / Output của unit `PretalxSerializer.get_with_fallback` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-132 `PretalxSerializer.get_with_fallback`
`api/serializers/mixins.py:117-126` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | `dict` | Từ điển dữ liệu cập nhật (có thể chứa hoặc không chứa `key`) |
| `key` | tham số | `str` | Tên khóa/thuộc tính cần lấy |
| `self.instance` | thuộc tính `self` | `object \| None` | `None`, hoặc đối tượng có/không có thuộc tính tên `key` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `key in data` | Trả về `data[key]` (kể cả khi `data[key]` là `None`, `0`, `""` hay `False`) |
| `key not in data` và `self.instance` tồn tại (truthy) | Trả về `getattr(self.instance, key, None)` |
| `key not in data` và `self.instance` là `None` (falsy) | Trả về `None` |
