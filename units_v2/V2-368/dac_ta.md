### V2-368 `SpeakerProfile.get_display_name`
`person/models/profile.py:167-171` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.name` | trạng thái `self` | str \| None | chuỗi không rỗng (độ dài ≥ 1); chuỗi rỗng `""` hoặc `None` |
| `self.user` | trạng thái `self` | User \| None | `None`; hoặc đối tượng `user` có `user.name` rỗng/`None` hoặc không rỗng |
| `allow_empty` | tham số (mặc định `False`) | bool | `False`; `True` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.name` không rỗng | Trả về `self.name` |
| `self.name` rỗng/`None`, có `self.user` và `self.user.name` không rỗng | Trả về `self.user.name` |
| Không có tên (`self.name` và `self.user.name` đều rỗng/`None`), `allow_empty=True` | Trả về `""` |
| Không có tên, `allow_empty=False` | Trả về `str(_("Unnamed speaker"))` (`"Unnamed speaker"`) |
