# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-176` (`TrackView.get_generic_title`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `TrackView.get_generic_title` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-176 `TrackView.get_generic_title`
`orga/views/cfp.py:721-729` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | đối tượng có `.name` \| `None` | đối tượng Track hợp lệ (truthy, có thuộc tính `name`); `None` (falsy) |
| `self.action` | thuộc tính `self` | `str` | `"create"`; các giá trị hành động khác (`"list"`, `"update"`, `""`, ...) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `instance` truthy | `phrases.submission.track + f" {phrases.base.quotation_open}{instance.name}{phrases.base.quotation_close}"` |
| `instance` là `None` và `self.action == "create"` | `_("New track")` |
| `instance` là `None` và `self.action != "create"` | `_("Tracks")` |
