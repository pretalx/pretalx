# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-273` (`CRUDView.form_handler`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `CRUDView.form_handler` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-273 `CRUDView.form_handler`
`common/views/generic.py:391-398` · phương thức (`@transaction.atomic`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | đối tượng request chứa `POST` và `FILES` |
| `self.object` | thuộc tính `self` | Model \| None | đối tượng đang cập nhật hoặc `None` (khi tạo mới) |
| Trạng thái `form.is_valid()` | kết quả từ `self.get_form(...)` | bool | `True` (dữ liệu form hợp lệ); `False` (dữ liệu form không hợp lệ) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `form.is_valid()` là `True` | Gọi `self.get_form(instance=self.object, data=request.POST, files=request.FILES)` rồi trả về `self.form_valid(form)` |
| `form.is_valid()` là `False` | Gọi `self.get_form(instance=self.object, data=request.POST, files=request.FILES)` rồi trả về `self.form_invalid(form)` |
