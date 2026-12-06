### V2-252 `FetchModeMixin.get_queryset`
`common/models/managers.py:13-17` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `settings.FETCH_MODE_RAISE` | cấu hình Django (`settings`) | bool | `True` (bật chế độ `FETCH_RAISE`) hoặc `False` (tắt) |
| `super().get_queryset()` | lớp cha | QuerySet | đối tượng queryset hỗ trợ `.fetch_mode(models.FETCH_RAISE)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `settings.FETCH_MODE_RAISE` là `True` | Gọi `qs.fetch_mode(models.FETCH_RAISE)` và trả về queryset mới |
| `settings.FETCH_MODE_RAISE` là `False` | Không gọi `.fetch_mode(...)`, trả về nguyên `qs` từ `super().get_queryset()` |
