# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-077` (`PretalxTable.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/table.py`

Dưới đây là đặc tả Input / Output của unit `PretalxTable.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-077 `PretalxTable.__init__`
`common/tables/table.py:133-161` · hàm khởi tạo (`__init__`) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event`, `user`, `filterset`, `for_export` | tham số keyword | Any / bool | bất kỳ đối tượng sự kiện/người dùng/filterset; `for_export` là `False` (mặc định) hoặc `True` |
| `has_update_permission` | tham số keyword | bool \| None | `None` (tự tính bằng `self.has_event_permission(self.update_permission)`); hoặc `True`/`False` truyền tường minh |
| `has_delete_permission` | tham số keyword | bool \| None | `None` (tự tính bằng `self.has_event_permission(self.delete_permission)`); hoặc `True`/`False` truyền tường minh |
| `self.default_columns` | thuộc tính lớp/instance | list/tuple \| None | danh sách cột mặc định khác `None`; hoặc `None` (cấu hình thiếu) |
| `self._order_by` (sau `super().__init__`) | trạng thái từ lớp cha | tuple/list \| None | rỗng/falsy (`None`, `()`) → gọi `self._reflect_data_ordering()`; hoặc có giá trị truthy → không gọi |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `has_update_permission is None` / `has_delete_permission is None` | Tự động tính qua `self.has_event_permission(...)` rồi gán lên `self` |
| `has_update_permission` / `has_delete_permission` được truyền rõ (`True`/`False`) | Dùng trực tiếp giá trị truyền vào, không gọi `self.has_event_permission(...)` cho quyền tương ứng |
| `self.default_columns is None` | Ném `ImproperlyConfigured(f"{type(self).__name__} must declare default_columns.")` |
| `self.default_columns` khác `None` và `not self._order_by` | Gọi `super().__init__(*args, **kwargs)` và gọi `self._reflect_data_ordering()` |
| `self.default_columns` khác `None` và `self._order_by` truthy | Gọi `super().__init__(*args, **kwargs)`, không gọi `self._reflect_data_ordering()` |
