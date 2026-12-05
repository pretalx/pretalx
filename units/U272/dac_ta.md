### U272 `Command.build_room`
`common/management/commands/create_test_event.py:134-144` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên màu ngẫu nhiên | môi trường (Faker) | str | ví dụ `"DarkSlateBlue"`, `"Red"` |
| chữ số ngẫu nhiên | môi trường (Faker) | int | 0–9 |
| `self.event` | self | `Event` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tạo và trả về một phòng của sự kiện. Tên = tên màu tách theo chữ hoa, nối bằng khoảng trắng, + " Room" (ví dụ `"Dark Slate Blue Room"`); vị trí = chữ số ngẫu nhiên |
