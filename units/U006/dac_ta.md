### U006 `ReviewTable.__init__`
`orga/tables/submission.py:606-709` · phương thức (khởi tạo) · CC 27

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event`, `user` | tham số (`kwargs`) | `Event`, `User` hoặc rỗng | thiếu một; đủ |
| `aggregate_method` | tham số / DB | str hoặc `None` | `None` (lấy từ cài đặt review, không có sự kiện thì `mean`); `median`; `mean` |
| `can_see_all_reviews`, `is_reviewer`, `can_view_speakers`, `can_accept_submissions` | tham số / quyền DB | bool hoặc `None` | `None` (tự tính); True; False |
| `independent_categories` | tham số / DB | list hoặc `None` | rỗng; có hạng mục độc lập đang bật |
| bài ở trạng thái `SUBMITTED` | DB | — | có; không |
| `for_export`, bộ lọc `tags` | self | — | đang xuất / không; lọc tag / không |

**Output** (cột của bảng)

| Điều kiện | Kết quả |
|---|---|
| Quyền là `None` | Tự tính: xem mọi review (quyền `list_all_review`); là người review (quyền tạo review hoặc đã có review); xem diễn giả (quyền xem danh sách diễn giả); chấp nhận bài (quyền chấp nhận/từ chối và có bài `SUBMITTED`); thiếu sự kiện/người dùng thì False |
| Mỗi hạng mục độc lập | Thêm cột `independent_score_<pk>` |
| Được chấp nhận bài | Thêm cột `actions` (không sắp xếp, không xuất) |
| Xem mọi review và `median` | Ẩn `mean_score` |
| Xem mọi review và khác `median` | Ẩn `median_score` |
| Không xem mọi review | Ẩn cả `mean_score` và `median_score` |
| Không là người review | Ẩn `user_score` |
| Không xem diễn giả | Ẩn `speakers` |
| Không xuất và không lọc theo tag | Ẩn `tags` |
