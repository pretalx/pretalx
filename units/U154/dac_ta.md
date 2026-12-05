### U154 `ActionsColumn._render_button`
`common/tables/columns.py:330-354` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action` | tham số | dict | có / không `title`; có / không `icon`; `color` |
| `record` | tham số | bản ghi | dùng để tính lớp và thuộc tính phụ |
| `url` | tham số | str hoặc `None` | `None`; URL |
| `label` | tham số | str hoặc rỗng | rỗng; có |

**Output**: chuỗi HTML

| Điều kiện | Kết quả |
|---|---|
| Có `label` | Lớp `btn btn-sm btn-<color>` + lớp phụ; nội dung có nhãn đã escape |
| Không có `label` | Lớp `table-action` + lớp phụ |
| Có `title` và có `label` | Thuộc tính `title="<title>"` |
| Có `title`, không có `label` | Thuộc tính `aria-label`, `data-toggle="tooltip"`, `data-tooltip`, `data-placement="left"` |
| Không có `title` | Không có thuộc tính tiêu đề |
| Có `icon` | Biểu tượng đứng đầu nội dung |
| `url` = `None` | `<button type="button" …>` |
| Có `url` | `<a href="<url đã escape>" …>` |
