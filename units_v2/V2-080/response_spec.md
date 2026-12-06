# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-080` (`EventForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/interfaces/forms/event.py`

Dưới đây là đặc tả Input / Output của unit `EventForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-080 `EventForm.__init__`
`event/interfaces/forms/event.py:191-248` · phương thức (khởi tạo) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `is_administrator` | tham số | bool | True; False (mặc định) |
| cờ `show_featured` của sự kiện | DB | str | `never`; khác |
| tên miền riêng | DB | str | có; rỗng |
| ngôn ngữ hệ thống | cấu hình | — | hiển thị; ẩn nhưng do plugin bật; ẩn |
| phông chữ có sẵn | plugin / môi trường | list | rỗng; có |
| cờ `use_tracks` | DB | bool | xem U349 |

**Output** (cấu hình các trường của form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Gợi ý tên miền riêng có hướng dẫn trỏ CNAME về `SITE_HOST`; gợi ý `show_featured` có liên kết trang nổi bật; gợi ý ngày kết thúc nhắc về việc dời slot |
| Luôn luôn | Giá trị đầu của `locales`, `content_locales` lấy từ sự kiện; lựa chọn `locales` gồm ngôn ngữ hiển thị hoặc do plugin bật |
| `show_featured` = `never` | Bỏ trường `featured_sessions_text` |
| Có tên miền riêng | Tiền tố hiển thị của slug = `"<tên miền>/"` |
| Không phải quản trị viên | Slug bị khóa, gợi ý "Please contact your administrator …" |
| Có phông chữ | Trường phông tiêu đề / nội dung có lựa chọn mặc định (Titillium Web / Muli) + các phông sắp theo tên |
| Không có phông | Bỏ hai trường phông |
| Luôn luôn | Cấu hình các trường đăng ký khán giả (U349) |
