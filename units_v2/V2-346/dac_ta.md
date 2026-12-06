### V2-346 `OrganiserDetail.get_context_data`
`orga/views/organiser.py:336-343` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| người dùng là quản trị viên | request | bool | True; False |
| `request.organiser` | request | `Organiser` hoặc rỗng | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Quản trị viên và có tổ chức | `submit_buttons_extra` = [liên kết xóa tổ chức] |
| Luôn luôn | `submit_buttons` = [nút lưu mặc định] |
