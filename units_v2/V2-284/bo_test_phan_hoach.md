# V2-284 · `AsyncFileDownloadMixin.start_async_download` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 568–582)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_284_AsyncFileDownloadMixin_start_async_download.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``settings.CELERY_TASK_ALWAYS_EAGER``, ``request.path``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `settings.CELERY_TASK_ALWAYS_EAGER` | P1: `True` (chạy đồng bộ) → gọi `cached_file.refresh_from_db()` và trả về `self._serve_cached_file(request, cached_file)`; P2: `False` (chạy bất đồng bộ) → trả về `redirect(f"{request.path}?async_id={result.id}")` | không có | không có biên số – chỉ phân hoạch |
| `request.path` | P1: đường dẫn URL hợp lệ (VD `"/orga/export/"`) → tạo URL redirect `{path}?async_id={result.id}` khi eager=False | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-284-BB-01 | `CELERY_TASK_ALWAYS_EAGER`: P1 (`True`) | Stub `CachedFile`, `now`, `settings.CELERY_TASK_ALWAYS_EAGER=True`, `self._serve_cached_file` trả về `resp` | `AsyncFileDownloadMixin.start_async_download(view, request)` | Gọi `bind_to_session`, `save`, `start_async_task`, `refresh_from_db`; trả về `resp` từ `_serve_cached_file` | Đúng như kết quả mong đợi | Pass |
| V2-284-BB-02 | `CELERY_TASK_ALWAYS_EAGER`: P2 (`False`); `request.path`: P1 | Stub `CachedFile`, `now`, `settings.CELERY_TASK_ALWAYS_EAGER=False`, `result.id="task-42"`, `request.path="/orga/export/"` | `AsyncFileDownloadMixin.start_async_download(view, request)` | Không gọi `refresh_from_db` và `_serve_cached_file`; trả về HTTP 302 redirect tới `"/orga/export/?async_id=task-42"` | Đúng như kết quả mong đợi | Pass |
