# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-036` (`EventDashboardView.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/dashboard.py`

Dưới đây là đặc tả Input / Output của unit `EventDashboardView.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-036 `EventDashboardView.get_context_data`
`orga/views/dashboard.py:314-466` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ngày hôm nay so với sự kiện | môi trường / DB | date | trước ngày bắt đầu; sau ngày kết thúc; đang diễn ra (1 ngày / nhiều ngày) |
| số slot, bài theo trạng thái | DB | int | 0; > 0 |
| số diễn giả | DB | int | 0 (dùng số người nộp); > 0 |
| số thư đã gửi | DB | int | — |
| quyền sửa sự kiện | DB | bool | — |
| sự kiện công khai | DB | bool | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `tiles` gồm các ô CfP, ô thư đã gửi (ưu tiên 80), ô review, ô plugin; sắp theo ưu tiên (thiếu hoặc 0 tính là 100) |
| Trước sự kiện | Ô "days until event start" (ưu tiên 10) |
| Sau sự kiện | Ô "days since event end" (ưu tiên 80) |
| Đang diễn ra nhiều ngày | `running_day`, `running_day_total` |
| Có slot hoặc bài chấp nhận | Ô "sessions" = số slot, hoặc chấp nhận + xác nhận; chú giải confirmed / unconfirmed |
| Có bài | Ô "proposals" kèm chú giải accepted / rejected |
| Có diễn giả | Ô "speakers" (ưu tiên 56) |
| Không có | Ô "submitters" (ưu tiên 60) |
| Có quyền sửa và sự kiện chưa công khai | `activation_blockers` = danh sách rào cản công khai; ngược lại `[]` |
| Luôn luôn | `attention_items` theo U053 |
