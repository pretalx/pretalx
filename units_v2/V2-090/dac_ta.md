### V2-090 `shred_speaker_profile`
`person/domain/profile.py:124-146` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `profile.is_managed` | thuộc tính tham số `profile` | bool | `True` (hồ sơ được quản lý), `False` (không phải hồ sơ quản lý) |
| `profile.submissions.exists()` | thuộc tính tham số `profile` | bool | `False` (không có bài nộp), `True` (có ít nhất 1 bài nộp) |
| `profile.answers` | thuộc tính tham số `profile` | QuerySet[Answer] | 0 câu trả lời; 1 câu trả lời; ≥2 câu trả lời |
| `profile.profile_picture` | thuộc tính tham số `profile` | File/Image \| None | có ảnh đại diện (truthy); `None` (không có ảnh) |
| `user` | tham số từ khóa | User \| None | `None` (mặc định); đối tượng người dùng thực hiện xóa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `profile.is_managed` là `False` | Ném `ValueError("Only managed speaker profiles can be deleted this way.")` |
| `profile.is_managed` là `True` và `profile.submissions.exists()` là `True` | Ném `ValueError("Speaker profiles with submissions cannot be deleted.")` |
| `profile.is_managed` là `True` và không có bài nộp | Xóa `mails`, lặp xóa từng `answer`, xóa `feedback`, xóa `logged_actions`; nếu có `profile_picture` thì gọi `picture.save(update_fields=["updated"])`; gọi `profile.delete()` và `event.log_action("pretalx.speaker.delete", person=user, orga=True, data=data)`; trả về `None` |
