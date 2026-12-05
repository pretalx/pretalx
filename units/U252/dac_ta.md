### U252 `is_deletable_speaker_profile`
`person/rules.py:44-55` · predicate · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | bất kỳ | không phải `SpeakerProfile`; hồ sơ không do ban tổ chức quản lý; hồ sơ do ban tổ chức quản lý |
| số bài đã đếm sẵn | obj | int hoặc thiếu | thiếu; 0; > 0 |
| bài của hồ sơ | DB | — | có; không |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Không phải hồ sơ diễn giả, hoặc không do ban tổ chức quản lý | `False` |
| Có số bài đếm sẵn | `True` khi bằng 0 |
| Còn lại | `True` khi không có bài nào |
