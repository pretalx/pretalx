# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-277` (`CRUDView.get_generic_title`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `CRUDView.get_generic_title` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-277 `CRUDView.get_generic_title`
`common/views/generic.py:500-503` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | Any \| None | đối tượng truthy (có biểu diễn chuỗi `str(instance)`); `None` (mặc định) hoặc đối tượng falsy |
| `self.model._meta.object_name` | thuộc tính `self.model` | str | tên đối tượng của model (ví dụ `"Room"`, `"Track"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `instance` truthy | Trả về `str(instance)` |
| `instance` là `None` hoặc falsy | Trả về `self.model._meta.object_name` |
