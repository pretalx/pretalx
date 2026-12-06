### V2-265 `PretalxTable.as_values`
`common/tables/table.py:249-258` · phương thức (generator) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `exclude_columns` | tham số | iterable tên cột hoặc `None` | `None`; có tên cột trong bảng; có tên không tồn tại |
| cột xuất | self | list | theo U233 |
| các dòng | self | list | rỗng; có; bản ghi có / không có `code` |

**Output**: generator các list

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Phần tử đầu: `["ID", tiêu đề các cột xuất không bị loại]` |
| Mỗi dòng | `[mã định danh, giá trị từng ô của các cột trên]` |
| Bản ghi có `code` khác rỗng | Mã định danh = `code` |
| Bản ghi không có `code` | Mã định danh = `pk` |
| Không có dòng | Chỉ có dòng tiêu đề |
