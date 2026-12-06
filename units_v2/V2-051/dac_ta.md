### V2-051 `validate_image`
`common/image.py:42-73` · hàm · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `f` | tham số | `None \| File \| dict` | `None`; đối tượng có `temporary_file_path()`; đối tượng file-like có `read()` (có hoặc không có `seek()` gọi được); `dict` có khóa `"content"` chứa bytes ảnh; ảnh hợp lệ, ảnh lỗi/không phải ảnh, hoặc ảnh quá lớn gây `DecompressionBombError`/`DecompressionBombWarning` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `f is None` | Trả về `None` ngay lập tức |
| `f` là ảnh hợp lệ (`_open_image(file).verify()` không lỗi) | Trả về `None`; nếu `f` có `seek` gọi được thì gọi `f.seek(0)` trước khi kết thúc |
| `_open_image` hoặc `verify()` ném `Image.DecompressionBombError` hoặc `Image.DecompressionBombWarning` | Ném `ValidationError` với thông báo kích thước pixel quá lớn |
| `_open_image` hoặc `verify()` ném ngoại lệ khác (`Exception`) | Ném `ValidationError` với thông báo file không phải ảnh hợp lệ hoặc bị hỏng |
