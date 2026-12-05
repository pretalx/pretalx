### U053 `EventDashboardView.get_attention_items`
`orga/views/dashboard.py:205-297` · phương thức · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `can_change_settings` | tham số | bool | True; False |
| sự kiện công khai | DB | bool | — |
| CfP đang mở, rào cản mã truy cập | DB | — | không; mọi track cần mã (`track`); mọi loại bài cần mã |
| `self.reviews_missing` | self | int | 0; > 0 |
| `counts["pending"]`, `counts["accepted"]` | tham số | int | 0; > 0 |
| quyền xem hộp thư đi, số thư chờ | DB | — | không quyền; 0; > 0 |

**Output**: list mục cần chú ý (theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| Có quyền cài đặt và sự kiện chưa công khai | Mục `{"type": "live"}` |
| Có quyền, CfP mở, mọi track cần mã | Cảnh báo "Your CfP is open, but every track requires an access code, …", liên kết tới trang track |
| Có quyền, CfP mở, rào cản khác | Cảnh báo "Your CfP is open, but nobody can submit a proposal without an access code.", liên kết tới loại bài |
| Có bài chờ review | Mục đếm, liên kết "Review now" |
| Có bài thay đổi đang chờ | Mục đếm, liên kết danh sách bài lọc theo trạng thái chờ (trừ nháp) |
| Có bài chấp nhận chưa xác nhận | Mục đếm, liên kết danh sách bài `accepted` |
| Có quyền và có thư chờ | Mục đếm, liên kết hộp thư đi |
