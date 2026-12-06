# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-276` (`CRUDView.reverse`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `CRUDView.reverse` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-276 `CRUDView.reverse`
`common/views/generic.py:494-498` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action` | tham số | str | tên hành động CRUD (ví dụ `"list"`, `"update"`, `"create"`) |
| `instance` | tham số | Any \| None | mặc định `None`; đối tượng truyền xuống `self.get_reverse_kwargs(action, instance)` |
| `self.url_name` | thuộc tính `self` | str | tiền tố tên URL (ví dụ `"rooms"`) |
| `self.namespace` | thuộc tính `self` | str \| None | chuỗi namespace khác rỗng (ví dụ `"orga"`); `None` hoặc `""` (không có namespace) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.namespace` truthy | Gọi `reverse(f"{self.namespace}:{self.url_name}.{action}", kwargs=self.get_reverse_kwargs(action, instance))` và trả về kết quả |
| `self.namespace` falsy (`None` hoặc `""`) | Gọi `reverse(f"{self.url_name}.{action}", kwargs=self.get_reverse_kwargs(action, instance))` và trả về kết quả |
