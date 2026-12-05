# U163 · `AsyncFileDownloadMixin.handle_async_download` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 548–566)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U163_AsyncFileDownloadMixin_handle_async_download.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET cached_file | P1: id CachedFile hợp lệ, có file, đúng session | P2: không phải UUID; P3: không tồn tại; P4: không có file; P5: không thuộc session; P6: rỗng/vắng | không có biên số – chỉ phân hoạch |
| GET async_id | P1: có -> _check_task_status; P2: vắng -> start_async_download | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U163-BB-01 | GET cached_file: P1 | CachedFile có file 'export.zip', bind_to_session cùng salt của view | GET ?cached_file=<uuid> | Trả FileResponse as_attachment, filename 'export.zip' | Đúng như kết quả mong đợi | Pass |
| U163-BB-02 | GET cached_file: P6; GET async_id: P1 | Mock _check_task_status | GET ?cached_file=&async_id=t1 | Gọi _check_task_status(request, 't1') và trả kết quả | Đúng như kết quả mong đợi | Pass |
| U163-BB-03 | GET cached_file: P6; GET async_id: P2 | Mock start_async_download | GET không tham số | Gọi start_async_download(request) và trả kết quả | Đúng như kết quả mong đợi | Pass |
| U163-BB-04 | GET cached_file: P2 | - | GET ?cached_file=abc | messages.error 'Export file not found. Please try again.'; redirect tới get_error_redirect_url() | Đúng như kết quả mong đợi | Pass |
| U163-BB-05 | GET cached_file: P3 | - | GET ?cached_file=<uuid ngẫu nhiên> | messages.error 'Export file not found. Please try again.'; redirect error url | Đúng như kết quả mong đợi | Pass |
| U163-BB-06 | GET cached_file: P4 | CachedFile tồn tại nhưng file rỗng | GET ?cached_file=<uuid> | messages.error 'Export file not found. Please try again.'; redirect error url | Đúng như kết quả mong đợi | Pass |
| U163-BB-07 | GET cached_file: P5 | CachedFile bind session khác/salt view khác | GET ?cached_file=<uuid> | messages.error 'Export file not found. Please try again.'; redirect error url | Đúng như kết quả mong đợi | Pass |
