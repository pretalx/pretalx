# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-054` (`SessionMiddleware.process_response`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/middleware/domains.py`

Dưới đây là đặc tả Input / Output của unit `SessionMiddleware.process_response` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-054 `SessionMiddleware.process_response`
`common/middleware/domains.py:29-69` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.session` | request | phiên hoặc không có | không có thuộc tính phiên; có |
| cookie phiên trong request | request | — | có; không |
| trạng thái phiên | request | — | rỗng / không rỗng; đã truy cập / chưa; đã sửa / chưa |
| `SESSION_SAVE_EVERY_REQUEST` | môi trường | bool | True; False |
| hết hạn khi đóng trình duyệt | request | bool | True; False |
| `response.status_code` | tham số | int | 500; khác |
| lưu phiên | DB | — | thành công; `UpdateError` (phiên đã bị xóa) |

**Output** (phản hồi được sửa và trả về)

| Điều kiện | Kết quả |
|---|---|
| Request không có phiên | Phản hồi không đổi |
| Có cookie phiên và phiên rỗng | Xóa cookie phiên; dừng |
| Phiên đã được truy cập | Thêm `Cookie` vào header `Vary` |
| Phiên đã sửa hoặc cấu hình lưu mỗi request, và mã phản hồi khác 500 | Lưu phiên (tạo phiên mới nếu gặp `UpdateError`); đặt cookie phiên với tên miền phù hợp, `secure` khi dùng HTTPS, `max_age`/`expires` theo thời hạn phiên (không đặt nếu phiên hết hạn khi đóng trình duyệt) |
| Mã phản hồi 500 | Không lưu phiên, không đặt cookie |
