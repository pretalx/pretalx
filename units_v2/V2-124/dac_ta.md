### V2-124 `SpeakerProfile.compute_guid`
`person/models/profile.py:191-205` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.user_id` | thuộc tính `self` | `int \| None` | truthy (gắn với user) hoặc `None` / falsy (không gắn user) |
| `self.user.code` | thuộc tính `self.user` (khi `self.user_id` truthy) | `str \| None` | chuỗi mã user khác rỗng; hoặc `""` / `None` |
| `self.code` | thuộc tính `self` | `str \| None` | chuỗi mã hồ sơ diễn giả khác rỗng; hoặc `""` / `None` (đối tượng chưa lưu) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.user_id` truthy và `self.user.code` khác rỗng | `str(uuid.uuid5(instance_id, f"user:{self.user.code}"))` |
| (`self.user_id` falsy hoặc `self.user.code` rỗng/`None`) và `self.code` khác rỗng | `str(uuid.uuid5(instance_id, f"speaker:{self.code}"))` |
| Cả `self.user.code` (nếu có) và `self.code` đều rỗng/`None` | `None` |
