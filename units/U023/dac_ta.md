### U023 `XLSXSerializer.render`
`common/tables/export.py:249-331` · phương thức · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table.export_name` | tham số | str hoặc rỗng | — |
| dữ liệu `table.as_values()` | tham số | dòng tiêu đề + các dòng | không có dòng dữ liệu; có |
| mỗi ô sau U074 | — | — | `None`; chuỗi URL `http(s)://`; chuỗi có `\n`; chuỗi khác; bool; `datetime` / `date` / `time`; số |
| `file` | tham số | đối tượng ghi được | — |

**Output** (file `.xlsx` được ghi)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Workbook có tiêu đề = `export_name`, tác giả `pretalx`; một sheet; dòng 1 là tiêu đề in đậm, cố định và lặp khi in; in ngang, vừa 1 trang ngang; bộ lọc tự động phủ từ tiêu đề tới dòng cuối |
| Ô `None` | Để trống |
| Chuỗi là URL | Ghi thành liên kết; nếu ghi liên kết lỗi thì ghi chuỗi thường |
| Chuỗi có `\n` | Ghi có định dạng xuống dòng |
| bool | Ô checkbox |
| `datetime` / `date` / `time` | Ô ngày giờ, định dạng `yyyy-mm-dd hh:mm` / `yyyy-mm-dd` / `hh:mm` |
| Số | Ô số |
| Độ rộng nội dung cột > 64 px | Đặt độ rộng cột theo nội dung lớn nhất (tính cả tiêu đề + 16 px), tối đa 500 px |
| Không có dòng dữ liệu | Chỉ có dòng tiêu đề |
