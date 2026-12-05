### U348 `Filterable.filterset`
`common/views/mixins.py:82-94` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bộ lọc của view | self | list | rỗng; có |
| tham số GET | request | `QueryDict` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bộ lọc | `None` |
| Có | `TableFilterSet` với dữ liệu GET, ngữ cảnh lọc, `form_id` = `"filter-form-<tên bảng lọc>"` |
