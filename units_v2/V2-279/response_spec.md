# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-279` (`OrgaCRUDView.get_generic_permission_object`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `OrgaCRUDView.get_generic_permission_object` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-279 `OrgaCRUDView.get_generic_permission_object`
`common/views/generic.py:817-820` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | thuộc tính `self` | Event \| None | đối tượng sự kiện (truthy); `None` (falsy) |
| `self.request.organiser` | thuộc tính `self.request` | Organiser \| None \| không tồn tại | đối tượng tổ chức (khi có thuộc tính `organiser`); `None` hoặc không có thuộc tính `organiser` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.event` có giá trị (truthy) | Trả về `self.event` |
| `self.event` là `None` (falsy) và `self.request` có thuộc tính `organiser` | Trả về `self.request.organiser` |
| `self.event` là `None` (falsy) và `self.request` không có thuộc tính `organiser` | Trả về `None` |
