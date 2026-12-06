# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-339` (`HtmlExportTriggerView.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/exports.py`

Dưới đây là đặc tả Input / Output của unit `HtmlExportTriggerView.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-339 `HtmlExportTriggerView.post`
`orga/views/exports.py:339-344` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event.cache.get("schedule_export_cached_file")` | thuộc tính `request` | `str \| UUID \| None` | có ID file cache (truthy) hoặc không có / rỗng (`None`, `""`) |
| `request.event.orga_urls.html_export_download` | thuộc tính `request` | `str` | URL tải bản export HTML |
| `event` | tham số | `str` | slug của sự kiện |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `cached_file_id` truthy | Xóa `CachedFile.objects.filter(id=cached_file_id).delete()`, xóa khóa `"schedule_export_cached_file"` trong `request.event.cache`, trả về `redirect(request.event.orga_urls.html_export_download)` |
| `cached_file_id` falsy (`None` hoặc `""`) | Không xóa `CachedFile` và không gọi `cache.delete`, trả về `redirect(request.event.orga_urls.html_export_download)` |
