# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-316` (`SpeakerTable.get_visible_submissions`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/speaker.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerTable.get_visible_submissions` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-316 `SpeakerTable.get_visible_submissions`
`orga/tables/speaker.py:323-335` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record` | tham số | object (User) | đã có thuộc tính `visible_submissions`; chưa có thuộc tính `visible_submissions` |
| `self.paginated_rows` | thuộc tính `self` | iterable[Row] | danh sách các dòng đang phân trang (0, 1 hoặc nhiều phần tử), mỗi dòng có `.record` |
| `self.event` | thuộc tính `self` | Event | sự kiện hiện tại truyền vào `submissions_for_user` |
| `self.user` | thuộc tính `self` | User | người dùng hiện tại truyền vào `submissions_for_user` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `record` đã có thuộc tính `visible_submissions` | Không gọi `prefetch_related_objects`, trả về trực tiếp `record.visible_submissions` |
| `record` chưa có thuộc tính `visible_submissions` và có mặt trong `self.paginated_rows` | Gọi `prefetch_related_objects` trên `[row.record for row in self.paginated_rows]` với `Prefetch("submissions", queryset=submissions_for_user(self.event, self.user).order_by("title"), to_attr="visible_submissions")`, sau đó trả về `record.visible_submissions` |
| `record` chưa có thuộc tính `visible_submissions` và không có mặt trong `self.paginated_rows` (ví dụ `paginated_rows` rỗng) | Gọi `prefetch_related_objects`, sau đó truy cập `record.visible_submissions` phát sinh `AttributeError` |
