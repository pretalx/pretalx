# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-280` (`OrgaCRUDView.form_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `OrgaCRUDView.form_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-280 `OrgaCRUDView.form_valid`
`common/views/generic.py:823-826` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | thuộc tính `self` (từ `self.request.event`) | Event \| None | đối tượng sự kiện (truthy); `None` (falsy) |
| `self.request.event` | thuộc tính `self.request` | Event \| None | đối tượng sự kiện cần gán cho `form.instance.event` khi `self.event` truthy |
| `form` | tham số | Form | đối tượng form có thuộc tính `instance` |
| `**kwargs` | tham số | dict | các tham số từ khóa bổ sung truyền tiếp cho `super().form_valid` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.event` có giá trị (truthy) | Gán `form.instance.event = self.request.event`, gọi và trả về kết quả `super().form_valid(form, **kwargs)` trong một `transaction.atomic` |
| `self.event` là `None` (falsy) | Không gán `form.instance.event`, gọi và trả về kết quả `super().form_valid(form, **kwargs)` trong một `transaction.atomic` |
