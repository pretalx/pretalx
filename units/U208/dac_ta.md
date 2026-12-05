### U208 `PretalxTable._reflect_data_ordering`
`common/tables/table.py:277-288` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| thứ tự của queryset dữ liệu | self | list | không có queryset / rỗng; khóa cuối không phải `pk`; khóa cuối là `pk` hoặc `-pk` |
| `order_by` của các cột | self | — | ánh xạ alias → khóa sắp xếp |

**Output** (`self._order_by`)

| Điều kiện | Kết quả |
|---|---|
| Thứ tự rỗng, hoặc khóa cuối không phải `pk` | Không đổi |
| Khóa cuối là `pk` và các khóa trước khớp cột | `_order_by` = alias cột tương ứng với các khóa trước `pk` |
| Không tách được đoạn nào | Không đổi |
