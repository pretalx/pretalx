# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-271` (`handle_csrf_failure`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/errors.py`

Dưới đây là đặc tả Input / Output của unit `handle_csrf_failure` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-271 `handle_csrf_failure`
`common/views/errors.py:100-103` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | request API (`path_info` bắt đầu bằng `"/api/"`); request web thông thường (`path_info` không bắt đầu bằng `"/api/"`) |
| `reason` | tham số | str | mặc định `""`; chuỗi lý do thất bại CSRF cụ thể |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `_api_error_response(request, f"CSRF Failed: {reason}", 403)` trả về response khác `None` (API request) | Trả về trực tiếp `JsonResponse` mã 403 chứa `{"detail": f"CSRF Failed: {reason}"}` và header `Access-Control-Allow-Origin: *` |
| `_api_error_response(...)` trả về `None` (web request) | Gọi `_render_in_event_context(request, lambda: csrf.csrf_failure(request, reason))` và trả về response của nó |
