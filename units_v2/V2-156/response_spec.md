# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-156` (`FunctionOrderMixin.apply_function_ordering`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/columns.py`

Dưới đây là đặc tả Input / Output của unit `FunctionOrderMixin.apply_function_ordering` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-156 `FunctionOrderMixin.apply_function_ordering`
`common/tables/columns.py:87-103` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.order_function_lookup` | thuộc tính `self` | `dict[str, Expression]` | từ điển rỗng `{}`; từ điển có 1 hoặc nhiều ánh xạ `{plain_field: func}` (tên trường đơn hoặc có `__`) |
| `queryset` | tham số | `QuerySet`-like | đối tượng hỗ trợ `.annotate(**kwargs)` trả về queryset mới |
| `descending` | tham số | `bool` | `False` (tăng dần), `True` (giảm dần) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.order_function_lookup` rỗng | `(queryset, [])`, không gọi `queryset.annotate` |
| `self.order_function_lookup` không rỗng, `descending=False` | Gọi `queryset.annotate(**{f"_sort_{plain_field.replace('__', '_')}": func})` cho từng mục; trả về `(annotated_queryset, ["_sort_..."])` |
| `self.order_function_lookup` không rỗng, `descending=True` | Gọi `queryset.annotate(...)` như trên; các khóa trả về có tiền tố `"-"` (`["-_sort_..."]`) |
