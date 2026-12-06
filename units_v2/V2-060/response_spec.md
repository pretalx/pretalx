# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-060` (`FormSignalMixin.extra_forms`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `FormSignalMixin.extra_forms` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-060 `FormSignalMixin.extra_forms`
`common/views/generic.py:76-92` · thuộc tính (`@cached_property`) · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.extra_forms_signal` | trạng thái `self` | `str \| None` | `None` / chuỗi rỗng `""`; đường dẫn dotted hợp lệ tới đối tượng signal có `send_robust` |
| `self.request` | trạng thái `self` | `HttpRequest` | có thuộc tính `event` hoặc không có `event` (`sender=None`) |
| `self.get_form_kwargs()` | trạng thái `self` | `dict` | các đối số từ khóa truyền cho `signal.send_robust` |
| Kết quả từ `signal.send_robust(...)` | phụ thuộc signal | `list[tuple[Any, Any]]` | rỗng `[]`; phần tử có `response` là `Exception` (bỏ qua), `list` các form (extend), đối tượng form đơn truthy (append), hoặc giá trị falsy (`None`, bỏ qua) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.extra_forms_signal` rỗng / `None` | Trả về `[]` |
| `self.extra_forms_signal` hợp lệ | Gọi `signal.send_robust(sender=getattr(request, "event", None), request=request, **kwargs)`; bỏ qua các `response` là `Exception` hoặc falsy; `extend` nếu `response` là `list`; `append` nếu `response` là đối tượng đơn truthy; trả về danh sách `forms` |
