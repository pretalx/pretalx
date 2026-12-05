### U263 `ProfileView.profile_form`
`cfp/views/user.py:101-115` · thuộc tính (cached, đưa vào context) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form được gửi là `profile` | request (POST) | bool | có; không |
| `self.can_edit_speaker` | self | bool | được sửa hồ sơ; không |
| hồ sơ diễn giả của người dùng | DB | `SpeakerProfile` | — |
| cấu hình trường của bước `profile` | cấu hình | dict | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `SpeakerProfileForm` của hồ sơ diễn giả, không có trường email, dùng cấu hình trường của bước `profile` |
| Form `profile` được gửi | Form gắn dữ liệu POST và file |
| Form khác được gửi, hoặc là GET | Form không gắn dữ liệu |
| Không được sửa hồ sơ | Form ở chế độ chỉ đọc |
