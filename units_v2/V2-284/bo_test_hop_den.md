# Bộ kiểm thử Hộp đen hợp nhất — V2-284 (`AsyncFileDownloadMixin.start_async_download`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_284_AsyncFileDownloadMixin_start_async_download.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `settings.CELERY_TASK_ALWAYS_EAGER`, `request.path`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `settings.CELERY_TASK_ALWAYS_EAGER` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (chạy đồng bộ) → gọi cached_file.refresh_from_db() và trả về self._serve_cached_file(request, cached_file); P2: False (chạy bất đồng bộ) → trả về redirect(f'{request.path}?async_id={result.id}') | không có | không có biên số – chỉ phân hoạch |
| `request.path` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đường dẫn URL hợp lệ (VD '/orga/export/') → tạo URL redirect {path}?async_id={result.id} khi eager=False | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-284-BB-01` | Phân hoạch | CELERY_TASK_ALWAYS_EAGER: P1 (True) | Stub CachedFile, now, settings.CELERY_TASK_ALWAYS_EAGER=True, self._serve_cached_file trả về resp | AsyncFileDownloadMixin.start_async_download(view, request) | Gọi bind_to_session, save, start_async_task, refresh_from_db; trả về resp từ _serve_cached_file | Đúng như kết quả mong đợi | **Pass** |
| `V2-284-BB-02` | Phân hoạch | CELERY_TASK_ALWAYS_EAGER: P2 (False); request.path: P1 | Stub CachedFile, now, settings.CELERY_TASK_ALWAYS_EAGER=False, result.id='task-42', request.path='/orga/export/' | AsyncFileDownloadMixin.start_async_download(view, request) | Không gọi refresh_from_db và _serve_cached_file; trả về HTTP 302 redirect tới '/orga/export/?async_id=task-42' | Đúng như kết quả mong đợi | **Pass** |
