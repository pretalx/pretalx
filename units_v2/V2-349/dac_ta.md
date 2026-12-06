### V2-349 `SpeakerPasswordReset.get_object`
`orga/views/speaker.py:243-247` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `super().get_object()` | phương thức lớp cha (`SpeakerViewMixin.get_object`) | `SpeakerProfile` | đối tượng speaker có `speaker.user` tồn tại (truthy) hoặc `None` (falsy) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `speaker.user` là `None` / falsy | Ném ngoại lệ `Http404` |
| `speaker.user` tồn tại (truthy) | Trả về đúng đối tượng `speaker` |
