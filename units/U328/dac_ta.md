### U328 `SessionValidityMiddleware.__call__`
`common/middleware/security.py:64-65` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | — |
| kết quả `_gate(request)` | self | phản hồi hoặc rỗng | có phản hồi chặn; rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `_gate` trả phản hồi | Trả phản hồi đó, không gọi tầng sau |
| Còn lại | Phản hồi của tầng xử lý kế tiếp |
