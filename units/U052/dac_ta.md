### U052 `process_image`
`common/image.py:124-184` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `image` | tham số | file ảnh của model | đọc lỗi; đọc được nhưng rỗng hoặc định dạng không cho phép; ảnh hợp lệ |
| kiểu trường | DB | `ImageField` hoặc trường file khác | — |
| các trường ảnh thu nhỏ trên model | DB | — | có / không có trường; trường có / không có file |
| hướng xoay EXIF | tham số | int | 5–8 (ảnh xoay 90°); giá trị khác |
| kích thước tối đa | môi trường | `IMAGE_DEFAULT_MAX_WIDTH`, `_HEIGHT` | — |
| đuôi file gốc | tham số | str | `.webp`; đuôi khác |
| `generate_thumbnail` | tham số | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đọc ảnh lỗi | Ghi log lỗi, giữ nguyên file |
| Ảnh rỗng / định dạng không cho phép, trường không phải `ImageField` | Không làm gì |
| Ảnh rỗng / định dạng không cho phép, trường là `ImageField` | Xóa file ảnh và các ảnh thu nhỏ đang có, cập nhật bản ghi; lỗi khi xóa chỉ ghi log |
| Ảnh hợp lệ | Thu nhỏ để vừa kích thước tối đa (đảo chiều rộng / cao nếu ảnh xoay 90°), xoay theo EXIF, bỏ metadata, lưu thành `.webp` (U326) |
| Lưu WebP thất bại vì file đã bị thay | Dừng, không xóa file gốc, không tạo ảnh thu nhỏ |
| Lưu thành công và đuôi gốc không phải `.webp` | Xóa file gốc (lỗi bị bỏ qua) |
| Lưu thành công và `generate_thumbnail` = True | Tạo ảnh thu nhỏ cho mọi kích thước |
