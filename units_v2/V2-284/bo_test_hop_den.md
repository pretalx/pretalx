# Kiểm thử Hộp đen hợp nhất — V2-284 (`AsyncFileDownloadMixin.start_async_download`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_284_AsyncFileDownloadMixin_start_async_download.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Settings.CELERY_TASK_ALWAYS_EAGER | P1: True (chạy đồng bộ) → gọi cached_file.refresh_from_db() và trả về self._serve_cached_file(request, cached_file); P2: False (chạy bất đồng bộ) → trả về redirect(f'{request.path}?async_id={result.id}') | không có |
| Request.path | P1: đường dẫn URL hợp lệ (VD '/orga/export/') → tạo URL redirect {path}?async_id={result.id} khi eager=False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-284-BB-01` | Phân hoạch | CELERY_TASK_ALWAYS_EAGER: P1 (True) | Stub CachedFile, now, settings.CELERY_TASK_ALWAYS_EAGER=True, self._serve_cached_file trả về resp | AsyncFileDownloadMixin.start_async_download(view, request) | Gọi bind_to_session, save, start_async_task, refresh_from_db; trả về resp từ _serve_cached_file | Đúng như kết quả mong đợi | **Pass** |
| `V2-284-BB-02` | Phân hoạch | CELERY_TASK_ALWAYS_EAGER: P2 (False); request.path: P1 | Stub CachedFile, now, settings.CELERY_TASK_ALWAYS_EAGER=False, result.id='task-42', request.path='/orga/export/' | AsyncFileDownloadMixin.start_async_download(view, request) | Không gọi refresh_from_db và _serve_cached_file; trả về HTTP 302 redirect tới '/orga/export/?async_id=task-42' | Đúng như kết quả mong đợi | **Pass** |
