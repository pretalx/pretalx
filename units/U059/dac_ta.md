### U059 `draw_dt_line`
`agenda/views/ascii.py:127-182` · hàm · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `dt` | tham số | datetime | mốc thời gian của dòng |
| `is_tick` | tham số | bool | True (mốc :00 hoặc :30); False |
| `starting_events`, `running_events`, `ending_events` | tham số | dict phòng → slot hoặc `None` | mỗi phòng: có / không có bài bắt đầu, đang chạy, kết thúc tại `dt` |
| `rooms` | tham số | list tên phòng | 1 phòng; ≥ 2 phòng |
| `col_width` | tham số | int | độ rộng cột |
| `cards_by_id` | tham số | dict id slot → iterator dòng thẻ | phải còn dòng cho mỗi bài đang chạy |

**Output**

Kết quả là một chuỗi, gồm phần nhãn rồi lần lượt phần của từng phòng.

| Điều kiện | Kết quả |
|---|---|
| `is_tick` = True | Mở đầu bằng `"HH:MM --"`, ký tự lấp là `-` |
| `is_tick` = False | Mở đầu bằng 8 khoảng trắng, ký tự lấp là khoảng trắng |
| Phòng đầu có bài bắt đầu hoặc kết thúc | Ký tự giao nhau + `─` × `col_width` |
| Phòng đầu có bài đang chạy | `│` + dòng tiếp theo của thẻ bài đó |
| Phòng đầu trống | Ký tự lấp × (`col_width` + 1) |
| Mỗi cặp phòng liền kề | Ký tự nối (theo U101), rồi: dòng tiếp theo của thẻ nếu phòng phải có bài đang chạy; `─` × `col_width` nếu phòng phải có bài bắt đầu/kết thúc; ký tự lấp × `col_width` nếu trống |
| Phòng cuối có bài bắt đầu hoặc kết thúc / đang chạy / trống | Kết thúc bằng ký tự giao nhau / `│` / ký tự lấp |
| Iterator thẻ của bài đang chạy đã hết dòng | Ngoại lệ `StopIteration` |
