# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-159` (`TableSerializer.locale`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/export.py`

Dưới đây là đặc tả Input / Output của unit `TableSerializer.locale` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-159 `TableSerializer.locale`
`common/tables/export.py:73-79` · thuộc tính (`@cached_property`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.options.get("locale")` | thuộc tính `self.options` | `str \| None` | thuộc `self.event.locales`; `None` (không có khóa hoặc giá trị `None`); `ALL_LOCALES` (`"__all__"`); chuỗi khác không thuộc `self.event.locales` |
| `self.all_locales` | thuộc tính `self` | `bool` | `True` (hỗ trợ xuất tất cả ngôn ngữ), `False` |
| `self.event` | thuộc tính `self` | `Event`-like | có `locales` (danh sách mã ngôn ngữ) và `locale` (ngôn ngữ mặc định của sự kiện) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.options.get("locale")` nằm trong `self.event.locales` | Trả về chính giá trị `locale` đó |
| Không thuộc `self.event.locales`, `self.all_locales` là `True` và `locale` là `None` hoặc `ALL_LOCALES` (`"__all__"`) | Trả về `None` |
| Các trường hợp còn lại (`self.all_locales` là `False`, hoặc `locale` là ngôn ngữ không hợp lệ khác) | Trả về `self.event.locale` |
