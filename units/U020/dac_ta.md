### U020 `draw_grid_for_day`
`agenda/views/ascii.py:185-234` · hàm · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `day["rooms"]` | tham số | list dict `{name, talks}` | không phòng nào có bài; có bài |
| `day["first_start"]`, `day["last_end"]` | tham số | datetime, tùy chọn | có; không có (tự tính từ các bài) |
| `talk.start`, `talk.local_end` | tham số | datetime | các bài trong ngày |
| `col_width` | tham số | int, mặc định 20 | độ rộng cột |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bài nào trong mọi phòng | `None` |
| Có bài | Chuỗi nhiều dòng. Dòng 1: 8 khoảng trắng + `"| "` + tên các phòng (đệm đến `col_width - 2`, ngăn bởi `" | "`). Sau đó mỗi mốc 5 phút từ giờ bắt đầu đến giờ kết thúc là một dòng do `draw_dt_line` vẽ; các mốc :00 và :30 có nhãn giờ |
| Thiếu `first_start` / `last_end` | Dùng giờ bắt đầu sớm nhất / giờ kết thúc muộn nhất của các bài |

**Tùy chọn**
- Ghi chú: nếu hai bài chồng nhau trong cùng phòng, mỗi mốc chỉ lấy bài đầu tiên thỏa điều kiện.
