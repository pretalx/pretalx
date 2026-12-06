# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-025` (`TableExportViewData.get`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/exports.py`

Dưới đây là đặc tả Input / Output của unit `TableExportViewData.get` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-025 `TableExportViewData.get`
`orga/views/exports.py:162-190` · phương thức · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.kwargs["pk"]` | `self` | int / str | tồn tại `table_export` tương ứng trong `request.event.table_exports` hoặc không tồn tại |
| `request.event`, `request.user` | tham số `request` | Event, User | có quyền xuất (`can_export == True`) hoặc không (`False`) |
| `table_export.table_class` | từ `table_export` | Table class | `get_list_url(event)` trả về URL khác rỗng hoặc `None`/rỗng; `_meta.prefix`, `_meta.order_by_field` |
| `table_export.filters` | từ `table_export` | dict | rỗng hoặc chứa cặp filter; kết hợp `filterset` (`None` hoặc có các `table_filter` với `get_initial()` là `None`/khác `None`) |
| `table_export.ordering` | từ `table_export` | list[str] / rỗng | rỗng hoặc danh sách tên cột sắp xếp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm thấy `table_export` | Raise `Http404` |
| `can_export(...) == False` | Raise `Http404` |
| `table_class.get_list_url(event)` rỗng / `None` | Raise `Http404` |
| Hợp lệ, sau khi ghép `filters`, `filterset` (đặt `EMPTY_VALUE` cho filter có initial nhưng vắng trong `query`) và `ordering` mà `query` rỗng | `redirect(list_url)` |
| Hợp lệ, `query` không rỗng | `redirect(f"{list_url}?{query.urlencode()}")` |
