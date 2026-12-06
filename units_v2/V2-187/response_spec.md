# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-187` (`UserApiToken.has_endpoint_permission`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/auth_token.py`

Dưới đây là đặc tả Input / Output của unit `UserApiToken.has_endpoint_permission` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-187 `UserApiToken.has_endpoint_permission`
`person/models/auth_token.py:110-116` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.endpoints` | thuộc tính `self` | `dict[str, list[str]]` | ánh xạ tên endpoint sang danh sách quyền (có thể rỗng hoặc thiếu endpoint) |
| `endpoint` | tham số | `str` | tên endpoint cần kiểm tra (có mặt hoặc không có mặt trong `self.endpoints`) |
| `method` | tham số | `str` | `"partial_update"` (quy về `"update"`); khóa thuộc `PERMISSION_CHOICES` (`"list"`, `"retrieve"`, `"create"`, `"update"`, `"destroy"`, `"actions"`); chuỗi khác (quy về `"actions"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `method == "partial_update"` và `"update"` nằm trong `self.endpoints.get(endpoint, [])` | `True` (ngược lại `False`) |
| `method` thuộc `PERMISSION_CHOICES` và `method` nằm trong `self.endpoints.get(endpoint, [])` | `True` (ngược lại `False`) |
| `method` không phải `"partial_update"` và không thuộc `PERMISSION_CHOICES`, `"actions"` nằm trong `self.endpoints.get(endpoint, [])` | `True` (ngược lại `False`) |
| `endpoint` không tồn tại trong `self.endpoints` | `False` |
