# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-284` (`AsyncFileDownloadMixin.start_async_download`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/mixins.py`

Dưới đây là đặc tả Input / Output của unit `AsyncFileDownloadMixin.start_async_download` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-284 `AsyncFileDownloadMixin.start_async_download`
`common/views/mixins.py:568-582` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | đối tượng request có `request.path` (và session để `bind_to_session`) |
| `settings.CELERY_TASK_ALWAYS_EAGER` | cấu hình Django | bool | `True` (chạy đồng bộ) / `False` (chạy bất đồng bộ) |
| `self.async_download_expiry`, `self.async_download_salt`, `self.get_async_download_filename()`, `self.get_async_download_content_type()`, `self.start_async_task()`, `self._serve_cached_file()` | thuộc tính / phương thức `self` | timedelta, str, callable | các cấu hình và hook tạo/phục vụ file tải xuống |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `settings.CELERY_TASK_ALWAYS_EAGER` là `True` | Tạo `CachedFile`, gọi `bind_to_session`, `save`, `start_async_task`, `refresh_from_db`, rồi trả về kết quả `self._serve_cached_file(request, cached_file)` |
| `settings.CELERY_TASK_ALWAYS_EAGER` là `False` | Tạo `CachedFile`, gọi `bind_to_session`, `save`, `start_async_task`, rồi trả về `redirect(f"{request.path}?async_id={result.id}")` |
