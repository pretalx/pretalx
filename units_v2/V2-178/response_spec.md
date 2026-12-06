# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-178` (`EventDashboardView.get_plugin_tiles`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/dashboard.py`

Dưới đây là đặc tả Input / Output của unit `EventDashboardView.get_plugin_tiles` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-178 `EventDashboardView.get_plugin_tiles`
`orga/views/dashboard.py:299-306` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.event` | thuộc tính `self` | đối tượng Event | sự kiện hiện tại truyền làm `sender` cho signal `dashboard_tile.send_robust` |
| kết quả `dashboard_tile.send_robust(...)` | signal đầu vào | `list[tuple[receiver, response]]` | rỗng `[]`; phần tử có `response` là `list`; phần tử có `response` không phải `list` (vd `dict`); hỗn hợp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có receiver nào trả về | Trả về `[]` |
| Receiver trả về `response` là `list` | Mở rộng `tiles` bằng `tiles.extend(response)` |
| Receiver trả về `response` không phải `list` | Thêm vào `tiles` bằng `tiles.append(response)` |
| Nhiều receiver | Trả về `list` gồm tất cả tile theo đúng thứ tự duyệt |
