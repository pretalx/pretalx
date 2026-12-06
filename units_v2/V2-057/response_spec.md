# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-057` (`EventPluginSignal.send_robust`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/signals.py`

Dưới đây là đặc tả Input / Output của unit `EventPluginSignal.send_robust` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-057 `EventPluginSignal.send_robust`
`common/signals.py:91-125` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | `Event \| None \| Any` | đối tượng `Event` hợp lệ; `None`; đối tượng khác không phải `Event` |
| `**named` | tham số | `dict[str, Any]` | các đối số từ khóa chuyển tiếp cho từng receiver |
| `self.receivers` & `self.sender_receivers_cache` | trạng thái `self` | `list` / `dict` | rỗng hoặc `cache.get(sender) is NO_RECEIVERS`; có receiver hoạt động |
| `app_cache` | trạng thái module | `dict` | rỗng (kích hoạt `_populate_app_cache()`); đã có dữ liệu |
| `self.get_live_receivers(sender)` & `self._is_active` | trạng thái `self` | `list[Callable]` / `Callable` | danh sách 0, 1 hoặc nhiều receiver; từng receiver có thể active/inactive, trả giá trị bình thường hoặc ném `Exception` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `sender` khác falsy và không phải thực thể `Event` | Ném `ValueError("Sender needs to be an event.")` |
| `not self.receivers` hoặc `sender_receivers_cache.get(sender) is NO_RECEIVERS` | Trả về `[]` |
| Có receiver hợp lệ | Nếu `app_cache` rỗng thì gọi `_populate_app_cache()`; chỉ gọi các receiver mà `self._is_active(sender, receiver)` đúng; nếu receiver ném `Exception` thì ghi nhận `(receiver, err)` thay vì để lỗi lan truyền; trả về danh sách `(receiver, result_or_err)` đã sắp xếp theo `(receiver.__module__, receiver.__name__)` |
