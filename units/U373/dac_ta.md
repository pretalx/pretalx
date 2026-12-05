### U373 `TableExportView.get_queryset`
`orga/views/exports.py:58-64` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bảng người dùng được xuất | quyền | list lớp bảng | — |
| cấu hình xuất đã lưu | DB | QuerySet | thuộc bảng được phép / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Cấu hình xuất đã lưu của sự kiện mà bảng nằm trong danh sách được phép |
