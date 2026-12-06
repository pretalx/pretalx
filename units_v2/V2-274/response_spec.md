# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-274` (`CRUDView.get_form_kwargs`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `CRUDView.get_form_kwargs` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-274 `CRUDView.get_form_kwargs`
`common/views/generic.py:429-435` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.event` | thuộc tính `self.request` | Event \| None | đối tượng `event` (truthy, có thuộc tính `locales`); `None` hoặc không có thuộc tính `event` |
| `self.form_class` | thuộc tính `self` | type | lớp con của `PretalxI18nModelForm`; lớp khác không kế thừa `PretalxI18nModelForm`; không phải lớp (`TypeError` nếu `event` truthy) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `getattr(self.request, "event", None)` truthy VÀ `issubclass(self.form_class, PretalxI18nModelForm)` là `True` | Trả về `{"locales": event.locales, "event": event}` |
| `event` là `None`/falsy HOẶC `self.form_class` không kế thừa `PretalxI18nModelForm` | Trả về `{}` |
| `event` truthy và `self.form_class` không phải kiểu lớp (`type`) | Ném `TypeError` từ `issubclass()` |
