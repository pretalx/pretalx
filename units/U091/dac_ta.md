### U091 `PretalxTable._set_columns`
`common/tables/table.py:385-413` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `selected_columns` | tham số | list tên cột | rỗng; tên có trong bảng; tên không tồn tại; cột chỉ dùng khi xuất |
| `self.for_export` | self | bool | True; False |
| `self.exempt_columns` | self | list | cột luôn hiển thị |
| cột `pk`, `actions` | self | — | có / không có trong bảng |

**Output** (trạng thái bảng)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Cột hợp lệ = cột được chọn có trong bảng, và (đang xuất hoặc không phải cột chỉ dùng khi xuất) |
| Cột hợp lệ hoặc cột miễn trừ | Hiện |
| Cột khác | Ẩn |
| Luôn luôn | `sequence` = cột hợp lệ theo thứ tự chọn, rồi các cột còn lại |
| Có cột `pk` | `pk` đứng đầu |
| Có cột `actions` | `actions` đứng cuối |
| Luôn luôn | Xóa cache `export_columns` |
