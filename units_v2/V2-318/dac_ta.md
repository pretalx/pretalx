### V2-318 `SubmissionValuesMixin.get_filter_options`
`orga/tables/submission.py:177-183` · phương thức lớp · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `user` | tham số | `User` hoặc rỗng | rỗng / chưa lưu; chỉ là người review; có vai trò khác |

**Output**: dict tùy chọn bộ lọc

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tùy chọn của lớp cha + `can_view_speakers` |
| Người dùng đã lưu và chỉ là người review | Thêm `limit_tracks` = các track người đó được review |
