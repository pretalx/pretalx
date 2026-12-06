# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-281` (`get_htmx_current_url`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/helpers.py`

Dưới đây là đặc tả Input / Output của unit `get_htmx_current_url` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-281 `get_htmx_current_url`
`common/views/helpers.py:35-42` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.headers["HX-Current-URL"]` | thuộc tính `request.headers` | str \| None | URL hợp lệ cùng host & scheme (không query / có query); thiếu header hoặc chuỗi rỗng; URL khác host hoặc sai scheme HTTPS |
| `request.get_host()` | phương thức `request` | str | tên host cho phép (VD `"example.com"`) |
| `request.is_secure()` | phương thức `request` | bool | `True` (yêu cầu HTTPS) / `False` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thiếu header `HX-Current-URL` hoặc giá trị rỗng | Trả về `None` |
| URL có host không khớp `request.get_host()` hoặc không dùng HTTPS khi `request.is_secure()` là `True` | Trả về `None` |
| URL hợp lệ và không có query string | Trả về `parsed.path` |
| URL hợp lệ và có query string | Trả về `f"{parsed.path}?{parsed.query}"` |
