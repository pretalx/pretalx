### U248 `get_field_label`
`orga/views/cfp.py:839-847` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `field_key` | tham số | str | có nhãn CfP định sẵn; là trường của model; không |
| `model` | tham số | lớp model | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có nhãn định sẵn | Nhãn đó |
| Là trường của model | Tên hiển thị của trường |
| Còn lại | Khóa đổi `_` thành khoảng trắng, viết hoa chữ đầu mỗi từ |
