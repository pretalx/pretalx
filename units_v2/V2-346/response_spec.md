# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-346` (`OrganiserDetail.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/organiser.py`

Dưới đây là đặc tả Input / Output của unit `OrganiserDetail.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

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
