# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-145` (`JsonSubfieldMixin.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/mixins.py`

Dưới đây là đặc tả Input / Output của unit `JsonSubfieldMixin.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-145 `JsonSubfieldMixin.save`
`common/forms/mixins.py:82-94` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `super().save` | lớp cha trong MRO | callable \| không có | lớp cha có phương thức `save(*args, **kwargs)` / lớp cha không có `save` |
| `self.instance` | thuộc tính `self` | đối tượng có `.save()` | dùng khi lớp cha không có `save` |
| `self._apply_json_subfields` | phương thức `self` | callable | ghi lại các trường con JSON vào `instance` |
| `*args, **kwargs` | tham số | vị trí & từ khóa | `commit` không truyền (mặc định `True`), `commit=True`, `commit=False`; các đối số bổ sung chuyển tiếp cho `super().save` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Lớp cha có `save` | Gọi `instance = super().save(*args, **kwargs)` |
| Lớp cha không có `save` | Lấy `instance = self.instance` |
| Luôn luôn | Gọi `self._apply_json_subfields()` |
| `kwargs.get("commit", True)` là truthy | Gọi `instance.save()`, trả về `instance` |
| `kwargs.get("commit", True)` là `False` | Không gọi `instance.save()`, trả về `instance` |
