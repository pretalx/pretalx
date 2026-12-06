# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-336` (`EventWizard.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/event.py`

Dưới đây là đặc tả Input / Output của unit `EventWizard.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-336 `EventWizard.post`
`orga/views/event.py:650-656` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.storage.get_step_data("localisation")` | thuộc tính `self` | `dict \| None` | `None`, `{}` không có key `<prefix>-timezone`, hoặc dict chứa `<prefix>-timezone` là chuỗi múi giờ hợp lệ / không hợp lệ / rỗng |
| `self.get_form_prefix("localisation")` | phương thức `self` | `str` | tiền tố tên trường của bước `"localisation"` (vd `"localisation"`) |
| `*args`, `**kwargs` | tham số | tuple, dict | tham số truyền tiếp cho `super().post` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `tz` truthy và múi giờ hợp lệ | Gọi `timezone.activate(tz)` và trả về kết quả `super().post(*args, **kwargs)` |
| `tz` truthy nhưng `timezone.activate(tz)` ném `KeyError` hoặc `ValueError` | Lỗi được bỏ qua (`suppress(KeyError, ValueError)`), vẫn trả về kết quả `super().post(*args, **kwargs)` |
| `tz` falsy (`None` hoặc `""`, kể cả khi `get_step_data` trả `None`) | Không gọi `timezone.activate`, trả về kết quả `super().post(*args, **kwargs)` |
