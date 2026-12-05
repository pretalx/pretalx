### U153 `TemplateColumn.render`
`common/tables/columns.py:174-216` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record`, `value` | tham số | bản ghi, giá trị ô | — |
| `table.context` | tham số | dict, `Context`, hoặc rỗng | rỗng; dict; `Context` |
| `bound_column`, `bound_row` | tham số | cột, dòng | — |
| `self.template_context` | self | dict | rỗng; giá trị là hàm; giá trị thường |
| `self.extra_context` | self | dict | — |
| `self.template_code` / `self.template_name` | self | str | có mã template; chỉ có tên template |
| kết quả render | — | str | chỉ có khoảng trắng; có nội dung |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Template được render với ngữ cảnh gồm: `table`, các khóa của `template_context` (hàm thì gọi với `(record, table)`), bản ghi dưới tên đối tượng ngữ cảnh, `default`, `column`, `record`, `value`, `row_counter`, `extra_context` |
| Luôn luôn | Nội dung luôn được escape khi render; chế độ escape cũ của ngữ cảnh được khôi phục sau đó |
| Có `template_code` | Render từ chuỗi mã |
| Không có | Render từ template theo tên (đã cache) |
| Kết quả rỗng sau khi bỏ khoảng trắng | `self.placeholder` |
| Còn lại | Chuỗi HTML đã render |
