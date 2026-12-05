### U075 `log_initial`
`common/text/console.py:91-136` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| UID tiến trình | môi trường | int | 0 (root); khác; hệ điều hành không có `geteuid` |
| `CONFIG_FILES` | cấu hình | list | không có / rỗng; có |
| `DATABASES["default"]` | cấu hình | dict | có `NAME`, `ENGINE`; rỗng |
| `PLUGINS` | cấu hình | list | rỗng; ngắn (1 dòng); dài (> 92 ký tự) |
| `DEBUG` | cấu hình | bool | True; False |

**Output** (in ra terminal)

| Điều kiện | Kết quả |
|---|---|
| Chạy với quyền root | In đậm "You are running pretalx as root, why?" |
| Không có `geteuid` | Bỏ qua kiểm tra root |
| Không có `CONFIG_FILES` | Không in gì thêm |
| Còn lại | In một hộp gồm logo bên trái và các dòng: phiên bản (đậm), Settings, Database `<tên> (<backend>)`, Logging, Python, Source |
| Có plugin | Thêm dòng `Plugins:` (ngắt dòng ở 92 ký tự, dòng sau thụt 11 khoảng trắng) |
| `DEBUG` | Thêm dòng đậm "DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!" |
