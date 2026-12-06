# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-369` (`SpeakerProfile.get_instance_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/profile.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerProfile.get_instance_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-369 `SpeakerProfile.get_instance_data`
`person/models/profile.py:242-257` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._state.adding` | trạng thái `self` | bool | `True` (đối tượng mới chưa lưu DB); `False` (đối tượng đã lưu DB) |
| `self.name` | trạng thái `self` | str \| None | chuỗi không rỗng; rỗng `""` hoặc `None` |
| `self.email` | trạng thái `self` | str \| None | email trên hồ sơ hoặc `None` |
| `self.user` | trạng thái `self` | User \| None | đối tượng `user` (có `name`, `email`) hoặc `None` |
| `self.profile_picture_id` / `self.profile_picture` | trạng thái `self` | int \| None / object | có `profile_picture_id` và `profile_picture.avatar` truthy; hoặc `None` / không có avatar |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._state.adding == True` | Trả về dict từ `super().get_instance_data()` sau khi đã loại bỏ khóa `"invitation_token"` (nếu có) |
| `self._state.adding == False` | Trả về `super().get_instance_data() \| data` (bổ sung `"name"`, `"email"`, `"user_email"`, `"profile_picture"`), sau khi đã loại bỏ khóa `"invitation_token"` (nếu có) |
