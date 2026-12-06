# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-292` (`BaseEventExtraLinkFormSet.get_queryset`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/interfaces/forms/event.py`

Dưới đây là đặc tả Input / Output của unit `BaseEventExtraLinkFormSet.get_queryset` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-292 `BaseEventExtraLinkFormSet.get_queryset`
`event/interfaces/forms/event.py:424-427` · phương thức · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._queryset` | trạng thái `self` | `QuerySet` (tùy chọn) | chưa tồn tại thuộc tính `_queryset`; hoặc đã tồn tại thuộc tính `_queryset` |
| `self.role` | trạng thái `self` | `str` | vai trò dùng để lọc `filter(role=self.role)` (ví dụ `"header"`, `"footer"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self` chưa có `_queryset` | Gọi `super().get_queryset().filter(role=self.role)`, lưu kết quả vào `self._queryset` và trả về |
| `self` đã có `_queryset` | Trả về ngay `self._queryset`, không gọi lại `super().get_queryset()` |
