# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-312` (`TrackTable.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/cfp.py`

Dưới đây là đặc tả Input / Output của unit `TrackTable.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-312 `TrackTable.__init__`
`orga/tables/cfp.py:181-185` · phương thức (khởi tạo) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cờ `attendee_signup` của sự kiện | DB | bool | bật; tắt |

**Output** (`self.exclude`)

| Điều kiện | Kết quả |
|---|---|
| Tắt | Thêm cột `attendee_signup_required` vào danh sách ẩn |
| Bật | Giữ nguyên |
