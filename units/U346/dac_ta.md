### U346 `OrgaTableMixin._clamp_page_size`
`common/views/generic.py:688-693` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `size` | tham số | int | nhỏ hơn / bằng / lớn hơn giới hạn |
| giới hạn tối đa | self (`max_page_size`) hoặc cấu hình (`MAX_PAGINATION_LIMIT`) | int hoặc rỗng | rỗng / 0; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có giới hạn | `min(giới hạn, size)` |
| Không có giới hạn | `size` |
