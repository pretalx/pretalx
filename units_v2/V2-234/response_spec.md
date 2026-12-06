# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-234` (`NamespacedCache.get_many`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/cache.py`

Dưới đây là đặc tả Input / Output của unit `NamespacedCache.get_many` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-234 `NamespacedCache.get_many`
`common/cache.py:45-50` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `keys` | tham số | `list[str]` | danh sách khóa cần lấy: rỗng `[]`, 1 phần tử, nhiều phần tử |
| `self.cache.get_many(...)` | trạng thái `self.cache` | `dict[str, Any]` | dict trả về từ backend cache (rỗng khi cache miss hết, hoặc chứa một phần / toàn bộ khóa đã gắn prefix) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.cache.get_many(self._prefix_keys(keys))` trả về dict rỗng | Trả về `{}` |
| `self.cache.get_many(self._prefix_keys(keys))` trả về các cặp `(prefixed_key, value)` | Trả về dict ánh xạ `{self._strip_prefix(key): value}` cho mọi phần tử tìm thấy |
