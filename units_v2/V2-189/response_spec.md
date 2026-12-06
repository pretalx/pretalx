# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-189` (`UserEventPreferences.clear`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/preferences.py`

Dưới đây là đặc tả Input / Output của unit `UserEventPreferences.clear` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-189 `UserEventPreferences.clear`
`person/models/preferences.py:111-123` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `path` | tham số | `str` | đường dẫn phân tách bởi dấu chấm tới khóa cần xóa; qua `self._retrieve_parent(path, create=False)` trả về `(parent, key)` với `parent` là `dict` (có hoặc không có `key`) hoặc không phải `dict` (`None`/kiểu khác) |
| `commit` | tham số | `bool` | `False` (mặc định, không lưu DB); `True` (gọi `self.save()`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `parent` là `dict` và chứa `key` | Xóa `key` khỏi `parent`; gọi `self.save()` nếu `commit=True`, ngược lại không gọi; trả về `None` |
| `parent` là `dict` nhưng không chứa `key` | Giữ nguyên `parent` (bỏ qua âm thầm); gọi `self.save()` nếu `commit=True`; trả về `None` |
| `parent` không phải `dict` (`None` hoặc kiểu khác) | Không ném lỗi (bỏ qua âm thầm); gọi `self.save()` nếu `commit=True`; trả về `None` |
