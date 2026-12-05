### U364 `SpeakerInformationTable.__init__`
`orga/tables/speaker.py:63-67` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện có track đang dùng | DB | bool | True; False |

**Output** (`self.exclude`)

| Điều kiện | Kết quả |
|---|---|
| False | Thêm cột `limit_tracks` vào danh sách ẩn |
| True | Giữ nguyên |
