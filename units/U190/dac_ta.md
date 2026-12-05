### U190 `HtmlExportDownloadView.get`
`orga/views/exports.py:368-376` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `async_id` / `cached_file` | request | str | có; không |
| id file xuất đã cache | cache sự kiện | str hoặc rỗng | không; có, file còn; có, file không còn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có tham số, file cache còn | Phản hồi tải file đó |
| Không có tham số, id cache có nhưng file không còn | Xóa id khỏi cache; xử lý tải bất đồng bộ |
| Còn lại | Xử lý tải bất đồng bộ (U163) |
