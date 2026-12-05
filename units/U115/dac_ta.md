### U115 `EnhancedSelectMixin.create_option`
`common/forms/widgets.py:311-328` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | giá trị lựa chọn | rỗng; có `instance` (đối tượng model); không có `instance` |
| `self.description_field` | self | tên thuộc tính hoặc rỗng | rỗng; có (giá trị trên đối tượng rỗng / khác rỗng) |
| `self.color_field` | self | tên thuộc tính, hàm, hoặc rỗng | rỗng; tên thuộc tính (giá trị rỗng / khác rỗng); hàm |

**Output** (dict lựa chọn của widget)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lựa chọn chuẩn của Django |
| Có `instance`, có trường mô tả và giá trị khác rỗng | Thêm `data-description` |
| Có `instance`, có trường màu và giá trị khác rỗng | Thêm `data-color` |
| Không có `instance` và `color_field` là hàm | Thêm `data-color` = kết quả gọi hàm với `value` |
| Các trường hợp khác | Không thêm thuộc tính |
