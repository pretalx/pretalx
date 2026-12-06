### V2-237 `CssField.clean`
`common/forms/fields.py:214-220` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | cặp (file tải lên, văn bản CSS) | — |
| cần kiểm tra bổ sung | self (đặt trong lúc làm sạch) | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Quá trình làm sạch đánh dấu cần kiểm tra bổ sung | Chạy `validate` và các validator của trường trên giá trị đã làm sạch; lỗi thì ném `ValidationError` |
| Không cần kiểm tra bổ sung | Bỏ qua bước đó |
| Không có lỗi | Trả về giá trị đã làm sạch |
