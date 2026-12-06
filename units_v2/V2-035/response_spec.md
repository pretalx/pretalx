# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-035` (`orga_events`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/context_processors.py`

Dưới đây là đặc tả Input / Output của unit `orga_events` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-035 `orga_events`
`orga/context_processors.py:23-82` · hàm (context processor) · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| đường dẫn | request | str | bắt đầu `/orga/`; khác |
| người dùng | request | `User` | không có / ẩn danh; đã đăng nhập |
| `request.event` | request | `Event` hoặc rỗng | không có; có (có / không có tên miền riêng; công khai / không) |
| quyền | DB | — | xem sự kiện; xem lịch phía ban tổ chức |
| phiên con trong phiên | request | str | chưa có; có nhưng không còn tồn tại; còn |
| phản hồi các tín hiệu điều hướng, `html_head` | plugin | — | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Không phải `/orga/` | `{}` |
| Chưa đăng nhập | `{"settings"}` |
| Không có sự kiện | `settings` + `nav_global` (mục điều hướng toàn cục khác rỗng) |
| Có sự kiện | `settings`, `nav_event` (gộp các list phản hồi), `nav_settings`, `nav_settings_expanded` (đường dẫn trùng một mục cài đặt), `html_head`, `pagination_sizes` = `[50, 100, 250]` |
| Có tên miền riêng và (sự kiện chưa công khai mà có quyền xem, hoặc có quyền xem lịch) | `new_session` = khóa phiên con cho tên miền riêng; tạo mới (liên kết với phiên hiện tại) nếu chưa có hoặc không còn tồn tại |
