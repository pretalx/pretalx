### U103 `get_font_definitions`
`common/fonts.py:23-60` · hàm · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `fonts` | tham số | dict tên font → dict biến thể | — |
| `selected_fonts` | tham số | iterable tên font | rỗng; tên có trong `fonts`; tên không có |
| mỗi biến thể | tham số | tên biến thể → dict định dạng, hoặc giá trị khác | `regular`; `italic`; `bold`; `bolditalic`; giá trị không phải dict |
| định dạng của biến thể | tham số | dict định dạng → đường dẫn | có ít nhất một trong `woff2`, `woff`, `truetype`; không có cái nào |

**Output**

Kết quả là một chuỗi gồm các khối `@font-face`, mỗi dòng cách nhau bằng xuống dòng.

| Điều kiện | Kết quả |
|---|---|
| Không có font nào hợp lệ | `""` |
| Tên font không có trong `fonts` | Bỏ qua |
| Biến thể không phải dict, hoặc không có định dạng nào trong ba định dạng | Bỏ qua |
| Mỗi biến thể hợp lệ | Một khối: `font-family: "<tên>"`; `font-style: italic` cho `italic`/`bolditalic`, `normal` cho biến thể khác; `font-weight: bold` cho `bold`/`bolditalic`, `normal` cho biến thể khác; `src:` liệt kê các định dạng có mặt theo thứ tự woff2, woff, truetype dạng `url('<static>') format('<định dạng>')`; `font-display: swap` |
