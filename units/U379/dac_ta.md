### U379 `SpeakerInvite.get_object`
`orga/views/speaker.py:276-280` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| hồ sơ diễn giả | DB | `SpeakerProfile` | có tài khoản; chưa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có tài khoản | `Http404` |
| Chưa | Hồ sơ đó |
