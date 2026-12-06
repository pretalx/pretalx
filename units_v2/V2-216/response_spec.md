# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-216` (`PretalxViewSetMixin.get_serializer_context`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/mixins.py`

Dưới đây là đặc tả Input / Output của unit `PretalxViewSetMixin.get_serializer_context` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-216 `PretalxViewSetMixin.get_serializer_context`
`api/views/mixins.py:51-57` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.api_version` | self | `str` / `None` | phiên bản API (ví dụ `"v1"`, `None`) |
| `self.event` | self | `Event` / `None` | có `event` với thuộc tính `locales`; hoặc `None` |
| `self.request.GET.get("lang")` | self.request | `str` / `None` | không có / chuỗi rỗng; mã ngôn ngữ thuộc `self.event.locales`; mã ngôn ngữ không thuộc `self.event.locales` |

**Output**: `dict` (ngữ cảnh serializer kế thừa từ `super().get_serializer_context()`)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Gán `context["api_version"] = self.api_version` |
| `self.event` khác `None`, `lang` truthy và `lang in self.event.locales` | Gán thêm `context["override_locale"] = lang` và trả về `context` |
| Ngược lại (`self.event` falsy, thiếu/rỗng `lang`, hoặc `lang` không thuộc `self.event.locales`) | Không gán `"override_locale"` và trả về `context` |
