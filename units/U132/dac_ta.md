### U132 `get_language_from_query`
`common/middleware/locale.py:22-38` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `lang` | request (query) | str | không có / rỗng; có trong `supported` (không phân biệt hoa thường); mã hợp lệ theo `validate_language`; cùng tiền tố với một mã hỗ trợ (ví dụ `de-at` khi hỗ trợ `de`); không khớp |
| `supported` | tham số | list mã ngôn ngữ | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có `lang` | `None` |
| `lang` (chữ thường) có trong `supported` | Trả mã đó; ghi vào `request.COOKIES` dưới tên cookie ngôn ngữ |
| `validate_language` trả mã | Trả mã đó; ghi cookie |
| Có mã hỗ trợ bằng tiền tố hoặc bắt đầu bằng `<tiền tố>-` | Trả mã đầu tiên như vậy; ghi cookie |
| Không khớp | `None`, không ghi cookie |
