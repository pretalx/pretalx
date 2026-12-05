### U261 `RoomViewSet.get_unversioned_serializer_class`
`api/views/room.py:62-65` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.method` | request | str | phương thức an toàn (GET, HEAD, OPTIONS); phương thức khác |
| quyền `update` trên phòng | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Phương thức không an toàn, hoặc có quyền `update` | `RoomOrgaSerializer` (đầy đủ trường) |
| Phương thức an toàn và không có quyền `update` | `RoomSerializer` (trường công khai) |
