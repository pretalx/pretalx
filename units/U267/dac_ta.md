### U267 `check_pillow_webp`
`common/checks.py:246-266` · hàm (Django system check) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list hoặc `None` | rỗng; có giá trị |
| Pillow hỗ trợ WebP | môi trường | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `app_configs` có giá trị | `[]` |
| Pillow không hỗ trợ WebP | Một WARNING `pretalx.W005` "Pillow is installed without WebP support; …", kèm gợi ý cài lại Pillow |
| Còn lại | `[]` |
