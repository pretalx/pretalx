# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-174` (`SpeakerTable.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/speaker.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerTable.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-174 `SpeakerTable.__init__`
`orga/tables/speaker.py:265-272` · hàm khởi tạo (`__init__`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `has_arrived_permission` | tham số keyword-only (mặc định `None`) | `bool \| None` | `None` (tự truy vấn `self.has_event_permission("mark_arrived")`); `True`; `False` |
| `self.has_update_permission` | thuộc tính `self` (sau `super().__init__`) | `bool` | `True` (giữ nguyên `self.exclude`); `False` (bổ sung `self.sensitive_columns` vào `self.exclude`) |
| `self.exclude` | thuộc tính `self` (sau `super().__init__`) | `Iterable[str]` | danh sách/tuple các cột cần ẩn ban đầu |
| `self.sensitive_columns` | thuộc tính `self` | `Iterable[str]` | tập các cột nhạy cảm cần ẩn khi thiếu quyền cập nhật |
| `*args, **kwargs` | tham số | tuple / dict | tham số truyền chuyển tiếp cho `super().__init__(*args, **kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `has_arrived_permission is None` | Gọi `self.has_event_permission("mark_arrived")` và gán kết quả cho `self.has_arrived_permission` |
| `has_arrived_permission` là `True` hoặc `False` | Gán trực tiếp cho `self.has_arrived_permission`, không gọi `self.has_event_permission` |
| `self.has_update_permission` là `True` | `self.exclude` được chuyển sang `list` mới và không thêm `self.sensitive_columns` |
| `self.has_update_permission` là `False` | `self.exclude` được chuyển sang `list` và nối thêm `list(self.sensitive_columns)` |
