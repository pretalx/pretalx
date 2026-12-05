### U340 `title_segment`
`common/templatetags/page_title.py:9-13` · hàm (filter template) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | rỗng / chỉ khoảng trắng; chỉ `::`; có nội dung (có / không có `::` cuối) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Sau khi bỏ khoảng trắng và `::` cuối còn nội dung | `"<nội dung> :: "` |
| Còn lại | `""` |
