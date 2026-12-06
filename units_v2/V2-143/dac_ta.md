### V2-143 `check_admin_email`
`common/checks.py:102-115` · hàm (Django system check) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list hoặc `None` | rỗng (kiểm tra toàn hệ thống); có giá trị |
| `settings.ADMINS` | môi trường | list | rỗng; có địa chỉ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `app_configs` có giá trị | `[]` |
| `ADMINS` rỗng | Một thông báo mức INFO, mã `pretalx.I002`: "You have not admin contact address configured …" |
| Còn lại | `[]` |
