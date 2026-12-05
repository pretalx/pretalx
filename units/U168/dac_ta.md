### U168 `AddSpeakerForm._resolve_speaker`
`orga/forms/submission.py:241-257` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | form | `SpeakerProfile` hoặc khác | là hồ sơ; khác |
| `email` | form | str | rỗng; trùng hồ sơ có sẵn trong sự kiện; mới |
| `name`, `locale` | form | str | — |
| `user` | tham số | `User` | người thực hiện |

**Output**: `SpeakerProfile`

| Điều kiện | Kết quả |
|---|---|
| `speaker` là hồ sơ | Hồ sơ đó |
| Email trùng hồ sơ có sẵn | Hồ sơ có sẵn |
| Còn lại | Hồ sơ mới (tên, email, ngôn ngữ; rỗng thành `None`), ghi nhật ký bởi `user`; `created_profile` = True |
