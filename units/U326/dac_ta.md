### U326 `_save_image_as_webp`
`common/image.py:76-103` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `img` | tham số | ảnh PIL | — |
| `field` | tham số | trường file của model | — |
| `filename` | tham số | str | tên file đích |
| `source` | tham số | file nguồn đang xử lý | — |
| tên file đang lưu trong DB | DB | str | trùng tên file nguồn; khác (người dùng đã tải ảnh mới trong lúc xử lý) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Ảnh được ghi thành file WebP (chất lượng 95) |
| Tên file trong DB vẫn là file nguồn | Bản ghi được cập nhật trỏ tới file WebP; trả `True` |
| Tên file trong DB đã đổi | File WebP vừa ghi bị xóa, bản ghi giữ nguyên; trả `False` |
