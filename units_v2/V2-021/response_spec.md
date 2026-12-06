# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-021` (`post_create_event`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/event.py`

Dưới đây là đặc tả Input / Output của unit `post_create_event` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-021 `post_create_event`
`event/domain/event.py:53-84` · hàm · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có / không có logo |
| `user` | tham số | `User` | có / không có nhóm của tổ chức với quyền tất cả sự kiện + sửa cài đặt + sửa bài |
| `deadline` | tham số | `datetime` hoặc `None` | — |
| `display_settings` | tham số | dict hoặc rỗng | rỗng; mọi giá trị rỗng; có giá trị khác rỗng |

**Output** (thay đổi DB, trong transaction)

| Điều kiện | Kết quả |
|---|---|
| Có `deadline` | Hạn CfP = `deadline` theo múi giờ sự kiện |
| Có giá trị hiển thị khác rỗng | Ghi các khóa đó vào cài đặt hiển thị và lưu |
| Có logo | Xử lý ảnh logo |
| Người dùng chưa có quyền đầy đủ | Tạo nhóm "Team <tên sự kiện>" (sửa cài đặt, sửa bài), thêm người dùng, giới hạn nhóm ở sự kiện này |
| Đã có quyền | Không tạo nhóm |
