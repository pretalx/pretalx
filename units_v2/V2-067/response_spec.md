# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-067` (`task_export_schedule_html`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/tasks.py`

Dưới đây là đặc tả Input / Output của unit `task_export_schedule_html` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-067 `task_export_schedule_html`
`agenda/tasks.py:18-54` · hàm (Celery task) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event_id` | tham số | int | ID sự kiện không tồn tại; ID sự kiện tồn tại nhưng `current_schedule=None`; ID sự kiện tồn tại và có `current_schedule` |
| `cached_file_id` | tham số | str \| UUID \| None | `None`; ID của `CachedFile` không tồn tại; ID của `CachedFile` tồn tại (file zip xuất ra tồn tại hoặc thiếu) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm thấy `Event` theo `event_id` | Ghi log lỗi và trả về `None` |
| `Event` không có `current_schedule` | Ghi log lỗi và trả về `None` |
| Có truyền `cached_file_id` nhưng không tìm thấy `CachedFile` | Ghi log lỗi và trả về `None` |
| `cached_file_id` là `None` | Gọi `export_event_html(event, as_zip=True)` và trả về `None` |
| Tìm thấy `CachedFile` và file zip tồn tại | Gọi `export_event_html(event, as_zip=True)`, lưu nội dung zip vào `cached_file.file`, xóa file zip tạm và trả về `cached_file_id` |
| Tìm thấy `CachedFile` nhưng file zip không tồn tại (`FileNotFoundError`) | Ghi `LOGGER.exception(...)` và trả về `None` |
