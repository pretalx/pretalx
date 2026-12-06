# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-342` (`TeamView.invite_form`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/organiser.py`

Dưới đây là đặc tả Input / Output của unit `TeamView.invite_form` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-342 `TeamView.invite_form`
`orga/views/organiser.py:102-108` · thuộc tính (`@context`, `@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | trạng thái `self` | `str \| None` | `"update"`, `"detail"`, hoặc giá trị khác (`"create"`, `"list"`, `"delete"`, `None`) |
| `self.object` | trạng thái `self` | `Team \| None` | đối tượng tồn tại (truthy) hoặc `None` |
| `self.request.method` | trạng thái `self.request` | `str` | `"POST"` hoặc phương thức khác (`"GET"`) |
| `self.request.POST.get("form")` | trạng thái `self.request` | `str \| None` | `"invite"` hoặc giá trị khác / không có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.action not in ("update", "detail")` hoặc `not self.object` | Trả về `None` |
| `self.action in ("update", "detail")`, `self.object` truthy, `request.method == "POST"` và `POST.get("form") == "invite"` | Trả về `TeamInviteForm(self.request.POST, prefix="invite")` (bound form) |
| `self.action in ("update", "detail")`, `self.object` truthy, các trường hợp còn lại | Trả về `TeamInviteForm(None, prefix="invite")` (unbound form) |
