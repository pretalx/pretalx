### V2-208 `is_public_and_versioned`
`agenda/views/widget.py:55-62` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | có `request.GET` (chứa hoặc không chứa khóa `"v"`) và `request.event` |
| `event` | tham số | Event \| Any | tham số chữ ký hàm (không dùng trực tiếp; hàm kiểm tra `request.event`) |
| `version` | tham số | str \| None | `None` (mặc định), `""`, `"wip"`, hoặc chuỗi phiên bản khác (VD `"1.0"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `version` (hoặc `request.GET.get("v")` khi `version` falsy) bằng `"wip"` | `False` (không cache lịch trình bản nháp WIP, không gọi `is_widget_visible`) |
| Phiên bản khác `"wip"` (kể cả chuỗi rỗng) | Giá trị trả về của `is_widget_visible(None, request.event)` (`True` hoặc `False`) |
