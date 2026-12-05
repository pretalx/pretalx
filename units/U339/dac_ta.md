### U339 `TableFilterSet.filtered_count`
`common/tables/filters.py:601-605` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._filtered_qs` | self | QuerySet hoặc `None` | `None`; có (0 hoặc nhiều dòng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `None` | `0` |
| Còn lại | Số dòng của queryset đã lọc |
