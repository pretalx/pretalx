### U121 `filter_recipients`
`mail/domain/smtp.py:79-99` · hàm · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `to` | tham số | str hoặc list | chuỗi; list có phần tử rỗng; địa chỉ thuộc tên miền debug (`localhost`, `example.org`, `example.com`); địa chỉ thường |
| `DEBUG` | cấu hình | bool | True; False |
| backend mặc định | cấu hình | str | `locmem` (test); khác |

**Output**: list địa chỉ

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Chuỗi đổi thành list 1 phần tử; bỏ phần tử rỗng |
| Không `DEBUG` và backend không phải `locmem` | Bỏ địa chỉ kết thúc bằng tên miền debug |
| Còn lại | Giữ mọi địa chỉ khác rỗng |
