### U051 `get_font_css`
`common/fonts.py:63-101` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `display_settings["heading_font"]` | cấu hình | str | rỗng; tên font có sẵn; tên không có |
| `display_settings["text_font"]` | cấu hình | str | rỗng; tên font có sẵn; tên không có |
| font có sẵn của sự kiện | cấu hình / môi trường | dict | rỗng; có font |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cả hai font đều rỗng | `""` |
| Sự kiện không có font nào | `""` |
| Không font nào được chọn có trong danh sách font | `""` |
| Còn lại | Các khối `@font-face` của font được chọn (U103, nếu có), rồi khối `:root { … }` |
| Font tiêu đề hợp lệ | `:root` có `--font-family-title: "<font>", var(--font-fallback);` |
| Font văn bản hợp lệ | `:root` có `--font-family: "<font>", var(--font-fallback);` |
