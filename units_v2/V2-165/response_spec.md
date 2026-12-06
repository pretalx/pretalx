# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-165` (`OrgaCRUDView.get_reverse_kwargs`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `OrgaCRUDView.get_reverse_kwargs` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-165 `OrgaCRUDView.get_reverse_kwargs`
`common/views/generic.py:796-802` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | thuộc tính `self` | `Event \| None` | có đối tượng event (có thuộc tính `slug`); `None` |
| `self.organiser` | thuộc tính `self` | `Organiser \| None` | có đối tượng organiser (có thuộc tính `slug`); `None` |
| `*args, **kwargs` | tham số | tuple / dict | tham số truyền chuyển tiếp cho `super().get_reverse_kwargs(*args, **kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.event` có giá trị (khác `None`) | Trả về `dict` từ `super().get_reverse_kwargs(*args, **kwargs)` kèm `"event": self.event.slug` (ưu tiên `event`, không thêm `"organiser"` kể cả khi `self.organiser` có giá trị) |
| `self.event` là `None` và `self.organiser` có giá trị | Trả về `dict` từ `super().get_reverse_kwargs(*args, **kwargs)` kèm `"organiser": self.organiser.slug` |
| Cả `self.event` và `self.organiser` đều là `None` | Trả về nguyên `dict` từ `super().get_reverse_kwargs(*args, **kwargs)` không thêm khóa `"event"` hay `"organiser"` |
