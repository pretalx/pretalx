### U033 `PretalxTable._apply_ordering`
`common/tables/table.py:435-501` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `queryset` | tham số | QuerySet | — |
| `ordering` | tham số | list chuỗi | rỗng; có trường `-` / không |
| mỗi cột trong `ordering` | self | — | không có trong bảng; cột sắp xếp theo hàm (có ánh xạ hàm); cột có sắp xếp tùy chỉnh (ví dụ cột câu hỏi); cột có `order_by` (khóa có / không có `-`); trường của model; không sắp xếp được |

**Output**: QuerySet

| Điều kiện | Kết quả |
|---|---|
| `ordering` rỗng | `queryset` không đổi |
| Cột không có trong bảng / không sắp xếp được | Bỏ qua |
| Cột sắp xếp theo hàm | Thêm annotation và khóa sắp xếp của cột |
| Cột có sắp xếp tùy chỉnh | Thêm annotation và khóa sắp xếp của cột (U333) |
| Cột có `order_by` | Mỗi khóa đổi chiều theo yêu cầu: giảm dần → có `-`, tăng dần → bỏ `-` |
| Trường của model | Thêm tên trường, có `-` nếu giảm dần |
| Có ít nhất một khóa | Queryset sắp theo các khóa trên rồi `pk` (một lần gọi) |
| Không có khóa nào | Queryset không đổi thứ tự |
