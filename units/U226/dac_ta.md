### U226 `TiebreakerOrderingFilter.get_ordering`
`api/filters/ordering.py:11-18` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số sắp xếp | request (`?ordering=`) | list tên trường | rỗng; không chứa khóa chính; có chứa khóa chính (`pk`, tên hoặc `attname` của trường khóa chính, có thể có dấu `-`) |
| `queryset.model` | tham số | model Django | xác định tên trường khóa chính |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Danh sách đã chứa khóa chính (bỏ qua dấu `-`) | Giữ nguyên danh sách |
| Rỗng hoặc chưa có khóa chính | Danh sách + `"pk"` ở cuối |
