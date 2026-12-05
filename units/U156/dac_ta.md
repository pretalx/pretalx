### U156 `TableFilterSet.values`
`common/tables/filters.py:506-522` · thuộc tính (cached) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.apply_initials` | self | bool | True; False |
| `self.data` | request | `QueryDict` | không có tham số lọc nào; có |
| mỗi bộ lọc | self | — | tham số có trong dữ liệu / không; bộ lọc khả dụng / không |

**Output**: dict tên bộ lọc → giá trị

| Điều kiện | Kết quả |
|---|---|
| `apply_initials` và không có tham số nào | Áp giá trị khởi tạo vào dữ liệu trước khi đọc |
| Có tham số của bộ lọc nhưng bộ lọc không khả dụng | Giá trị = kết quả đọc từ dữ liệu rỗng (bỏ qua tham số) |
| Còn lại | Giá trị = kết quả đọc từ dữ liệu |
| Luôn luôn | Gán giá trị vào `value` của từng bộ lọc |
