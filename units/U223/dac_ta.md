### U223 `validate_unique_track_name`
`submission/validators/track.py:8-19` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `track` | tham số | `Track` | chưa có sự kiện; chưa có tên; đủ |
| track khác của sự kiện | DB | list | có / không có tên trùng (so chuỗi hiển thị) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Chưa có sự kiện hoặc tên | `None` |
| Trùng tên với track khác | `ValidationError` `{"name": "You already have a track by this name!"}` |
| Còn lại | `None` |
