### U351 `TrustedPlainMailTextPlaceholder.render`
`mail/domain/placeholders.py:165-166` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `context` | tham số | dict | có đủ các khóa đối số; thiếu khóa |
| `self._func`, `self._args` | self | hàm, list tên | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đủ khóa | Kết quả của hàm gọi với các đối số lấy từ `context` |
| Thiếu khóa | `KeyError` |
