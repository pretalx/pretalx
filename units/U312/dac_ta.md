### U312 `draw_ascii_schedule`
`agenda/views/ascii.py:249-252` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | dữ liệu lịch theo ngày | — |
| `output_format` | tham số | str, mặc định `"table"` | `"list"`; giá trị khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `output_format == "list"` | Lịch dạng danh sách (`draw_schedule_list(data)`) |
| Giá trị khác (kể cả `"table"`) | Lịch dạng lưới, độ rộng cột 20 (`draw_schedule_grid(data, col_width=20)`) |
