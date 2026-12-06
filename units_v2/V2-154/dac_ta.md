### V2-154 `remap_filters`
`common/receivers.py:86-92` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `filters` | tham số | `dict[str, list]` | từ điển rỗng `{}`; từ điển có 1 hoặc nhiều cặp `(param, values)` mà sau khi ánh xạ có hoặc không có `(new_param, new_values)` hợp lệ |
| `**maps` | tham số từ khóa | `dict` | các bảng ánh xạ truyền cho `_remap_filter` (`track_map`, `submission_type_map`, `tag_map`, `question_map`, `option_map`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `filters` rỗng | `{}` |
| Cặp `(param, values)` sau `_remap_filter` cho cả `new_param` và `new_values` đều truthy | Có trong dict kết quả với `result[new_param] = new_values` |
| Cặp `(param, values)` sau `_remap_filter` có `new_param` falsy hoặc `new_values` falsy | Bị bỏ qua, không xuất hiện trong dict kết quả |
