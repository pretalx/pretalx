### U324 `ImageField.validate`
`common/forms/fields.py:181-185` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | file mới tải lên; file đã lưu; rỗng | — |
| nội dung ảnh | tham số | — | ảnh hợp lệ; không phải ảnh hoặc hỏng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trường bắt buộc mà `value` rỗng | `ValidationError` (kiểm tra mặc định của trường) |
| `value` là file mới tải lên, nội dung không phải ảnh hợp lệ | `ValidationError` |
| `value` là file mới tải lên hợp lệ | Không lỗi |
| `value` là file đã lưu | Không kiểm tra lại nội dung, không lỗi |
