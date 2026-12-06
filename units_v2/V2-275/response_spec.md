# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-275` (`CRUDView.get_reverse_kwargs`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `CRUDView.get_reverse_kwargs` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-275 `CRUDView.get_reverse_kwargs`
`common/views/generic.py:489-492` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action` | tham số | str | tên hành động CRUD (ví dụ `"list"`, `"update"`, `"delete"`) |
| `instance` | tham số | Any \| None | mặc định `None` (hoặc giá trị falsy); đối tượng truthy có thuộc tính `self.lookup_field`; đối tượng truthy thiếu thuộc tính `self.lookup_field` |
| `self.lookup_field` | thuộc tính `self` | str | tên trường tra cứu (ví dụ `"pk"`, `"slug"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `instance` truthy và có thuộc tính `self.lookup_field` | Trả về `{self.lookup_field: getattr(instance, self.lookup_field)}` |
| `instance` là `None` (hoặc falsy) | Trả về `{}` |
| `instance` truthy nhưng không có thuộc tính `self.lookup_field` | Ném `AttributeError` |
