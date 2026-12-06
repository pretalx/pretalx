### V2-358 `create_speaker_profile`
`person/domain/profile.py:21-41` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `name` | tham số | str hoặc `None` | rỗng / `None`; có |
| `email` | tham số | str hoặc `None` | rỗng / `None`; có |
| `locale` | tham số | str hoặc `None` | rỗng / `None`; có |
| `log_user` | tham số | `User` hoặc `None` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có cả `name` lẫn `email` | `ValueError` |
| Còn lại | Hồ sơ diễn giả mới (nguồn ban tổ chức); giá trị rỗng lưu thành `None`; ghi nhật ký `pretalx.speaker.create` với email và tên hiển thị |
