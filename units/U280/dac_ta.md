### U280 `LargeResultSetPaginator.page`
`common/views/pagination.py:56-63` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `number` | tham số | int / str | không hợp lệ; 1; > 1 |
| `self.object_list` | self | QuerySet / list | số phần tử từ vị trí trang: 0; ≤ `per_page`; > `per_page` |
| `self.per_page` | self | int | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Số trang không hợp lệ | Ngoại lệ của `validate_number` |
| Trang > 1 không có phần tử | `EmptyPage` |
| Còn lại | Trang chứa tối đa `per_page` phần tử; `has_next` = True khi còn phần tử sau trang |
