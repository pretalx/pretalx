### V2-283 `OrderActionMixin.order_handler`
`common/views/mixins.py:483-487` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.POST["order"]` | thuộc tính `request.POST` | str \| None | chuỗi các ID phân cách bằng dấu phẩy (VD `"3,1,2"`); chuỗi rỗng `""` hoặc thiếu khóa `"order"` |
| `*args`, `**kwargs` | tham số | tuple, dict | các tham số bổ sung truyền tiếp cho `self.list` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.POST.get("order")` không rỗng (truthy) | Gọi `reorder_queryset(self.get_queryset(), order.split(","))`, sau đó trả về `self.list(request, *args, **kwargs)` |
| `request.POST.get("order")` rỗng hoặc không tồn tại (falsy) | Không gọi `reorder_queryset`, trả về trực tiếp `self.list(request, *args, **kwargs)` |
