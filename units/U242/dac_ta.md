### U242 `_validate_safe_extra_context`
`mail/domain/context.py:124-139` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `safe_extra_context` | tham số | dict hoặc rỗng | rỗng / `None`; mọi giá trị là `SafeString`, `EmailAlternativeString`, `UrlString`, int, float, `Decimal`; có giá trị kiểu khác (ví dụ str thường) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | Không lỗi |
| Mọi giá trị thuộc kiểu cho phép | Không lỗi |
| Có giá trị kiểu khác | `TypeError` "safe_extra_context['<khóa>'] must be a SafeString … got '<kiểu>'. …" |
