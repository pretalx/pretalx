### U241 `MailContext.render_placeholder`
`mail/domain/context.py:54-67` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `placeholder` | tham số | placeholder | đã có trong cache; chưa |
| kết quả render | — | — | thành công; `FieldFetchBlocked` / `DatabaseError`; lỗi khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đã có trong cache | Giá trị đã cache |
| Render thành công | Giá trị; lưu vào cache |
| `FieldFetchBlocked` / `DatabaseError` | Ném lại nguyên lỗi |
| Lỗi khác | `MailPlaceholderError` "Placeholder '<id>' raised <Loại lỗi>: <thông điệp>" |
