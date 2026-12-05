### U375 `ExportDownloadMixin.get_async_download_filename`
`orga/views/exports.py:205-210` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên bản xuất | self | str | slug hóa ra rỗng; có |
| slug, múi giờ sự kiện | DB | — | — |
| đuôi file của bộ chuyển đổi | self | str | ví dụ `csv`, `xlsx` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `"<slug sự kiện>_<tên>_<YYYY-MM-DD_HH-MM>.<đuôi>"`; tên = slug của tên bản xuất, rỗng thì `"export"`; thời gian theo múi giờ sự kiện |
