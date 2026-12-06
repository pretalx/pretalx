# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-180` (`TeamView.get_generic_title`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/organiser.py`

Dưới đây là đặc tả Input / Output của unit `TeamView.get_generic_title` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-180 `TeamView.get_generic_title`
`orga/views/organiser.py:90-98` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | đối tượng có `.name` \| `None` | đối tượng Team hợp lệ (truthy, có thuộc tính `name`); `None` (falsy) |
| `self.action` | thuộc tính `self` | `str` | `"create"`; các giá trị hành động khác (`"list"`, `"update"`, `""`, ...) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `instance` truthy | `phrases.orga.team + f" {phrases.base.quotation_open}{instance.name}{phrases.base.quotation_close}"` |
| `instance` là `None` và `self.action == "create"` | `_("New team")` |
| `instance` là `None` và `self.action != "create"` | `_("Teams")` |
