# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-112` (`Event.named_plugin_locales`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/models/event.py`

Dưới đây là đặc tả Input / Output của unit `Event.named_plugin_locales` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-112 `Event.named_plugin_locales`
`event/models/event.py:514-524` · thuộc tính `@cached_property` · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.named_locales` | thuộc tính `self` | list[tuple[str, str]] \| dict[str, str] | danh sách/dict ánh xạ `(code, name)` bổ sung/ghi đè lên bản sao `LANGUAGE_NAMES` |
| `register_locales.send(sender=self)` | Django signal | list[tuple[receiver, iterable]] | 0, 1 hoặc nhiều receiver; mỗi `locales` có 0, 1 hoặc nhiều phần tử là `tuple(code, label)` hoặc chuỗi `str` (có hoặc không có trong `LANGUAGE_NAMES`/`named_locales`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có receiver hoặc mọi `locales` đều rỗng | Trả về `{}` (dict rỗng) |
| Phần tử `locale` là `tuple(code, label)` | Gán `result[code] = label` |
| Phần tử `locale` là `str` tồn tại trong `LANGUAGE_NAMES` hoặc `self.named_locales` | Gán `result[locale] = locale_names[locale]` (ưu tiên tên ghi đè từ `self.named_locales`) |
| Phần tử `locale` là `str` không tồn tại trong `locale_names` | Gán `result[locale] = locale` (fallback về chính mã ngôn ngữ) |
