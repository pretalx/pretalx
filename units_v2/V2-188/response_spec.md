# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-188` (`UserApiToken.get_endpoint_permissions_display`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/auth_token.py`

Dưới đây là đặc tả Input / Output của unit `UserApiToken.get_endpoint_permissions_display` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-188 `UserApiToken.get_endpoint_permissions_display`
`person/models/auth_token.py:170-181` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.endpoints` | thuộc tính `self` | `dict[str, list[str]]` | ánh xạ tên endpoint sang danh sách mã quyền (`list`, `retrieve`, `create`, `update`, `destroy`, `actions`, hoặc rỗng/mã lạ); có thể chứa endpoint thuộc hoặc không thuộc `ENDPOINTS` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.endpoints` rỗng hoặc mọi endpoint thuộc `ENDPOINTS` đều có danh sách quyền rỗng | `[]` |
| Endpoint thuộc `ENDPOINTS` có danh sách quyền không rỗng | Danh sách tuple `(f"/{endpoint}", permission_labels)` theo thứ tự của `ENDPOINTS`, trong đó `permission_labels` là danh sách chuỗi nhãn dịch (`str(label)`) tương ứng các khóa thuộc `PERMISSION_CHOICES` có mặt trong quyền của endpoint |
| Endpoint không nằm trong `ENDPOINTS` | Bỏ qua, không xuất hiện trong kết quả |
