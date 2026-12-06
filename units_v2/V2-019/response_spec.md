# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-019` (`EventMiddleware.__call__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/middleware/event.py`

Dưới đây là đặc tả Input / Output của unit `EventMiddleware.__call__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-019 `EventMiddleware.__call__`
`common/middleware/event.py:59-112` · phương thức · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| đường dẫn | request | str | không khớp URL nào; khớp URL ban tổ chức (`orga`, hoặc plugin dưới `/orga/`); khớp URL `agenda`; dưới `/api/`; khác |
| tên miền | request | str | tên miền chính; tên miền riêng của sự kiện; tên miền không khớp |
| sự kiện từ URL | DB | `Event` hoặc không có | có; không |
| URL của plugin | request | — | plugin ẩn; plugin hiển thị và đã bật cho sự kiện; hiển thị nhưng chưa bật |
| phản hồi từ view | — | — | có / không có header `Access-Control-Allow-Origin` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đường dẫn không khớp URL nào | Gắn sự kiện từ đường dẫn (để hiển thị trang lỗi theo giao diện sự kiện), rồi ném `Resolver404` |
| Cần chuyển hướng theo tên miền | Trả về phản hồi chuyển hướng |
| URL plugin hiển thị nhưng plugin chưa bật cho sự kiện | `Http404` |
| URL ban tổ chức và bước kiểm tra riêng trả về phản hồi | Trả phản hồi đó (đã cập nhật CSP) |
| Có sự kiện | Xử lý request trong phạm vi sự kiện |
| Không có sự kiện | Xử lý request bình thường |
| URL `agenda` thuộc `export`, `event.css`, `widget.messages`, hoặc URL dưới `/api/` (ngoài agenda), và phản hồi chưa có header CORS | Thêm `Access-Control-Allow-Origin: *` |
| Luôn luôn | Gắn vào request: `host`, `port`, `is_orga_url`, `event`, ngôn ngữ đã chọn; cập nhật CSP của phản hồi |
