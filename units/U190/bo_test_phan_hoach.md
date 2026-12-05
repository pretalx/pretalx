# U190 · `HtmlExportDownloadView.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 368–376)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U190_HtmlExportDownloadView_get.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET async_id / cached_file | P1: có 1 trong 2 -> bỏ qua cache, handle_async_download; P2: không có | - | không có biên số – chỉ phân hoạch |
| event.cache['schedule_export_cached_file'] | P1: id CachedFile tồn tại có file -> phục vụ; P2: không có giá trị; P3: id không tồn tại hoặc file rỗng -> xóa cache | P4: giá trị không phải UUID | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U190-BB-01 | GET async_id / cached_file: P1 | cache có id CachedFile hợp lệ | GET ?async_id=xyz | Không đọc cache; gọi handle_async_download -> kiểm tra trạng thái task xyz | Đúng như kết quả mong đợi | Pass |
| U190-BB-02 | GET async_id / cached_file: P2; event.cache['schedule_export_cached_file']: P1 | CachedFile c có file zip; cache khóa = str(c.id) | GET không tham số | _serve_cached_file -> FileResponse 200 với nội dung file; khóa cache vẫn giữ | Đúng như kết quả mong đợi | Pass |
| U190-BB-03 | event.cache['schedule_export_cached_file']: P2 | cache không có khóa | GET không tham số | handle_async_download -> start_async_download (redirect ?async_id=... hoặc trả file nếu chạy đồng bộ) | Đúng như kết quả mong đợi | Pass |
| U190-BB-04 | event.cache['schedule_export_cached_file']: P3 | cache chứa UUID không có trong DB | GET không tham số | event.cache.delete('schedule_export_cached_file') được gọi; tiếp tục handle_async_download | Đúng như kết quả mong đợi | Pass |
| U190-BB-05 | event.cache['schedule_export_cached_file']: P4 | cache chứa 'not-a-uuid' | GET không tham số | Mong đợi xóa cache và chạy lại export; thực tế ValidationError từ filter(id=...) -> HTTP 500 [NGHI LỖI: không bắt ValueError/ValidationError như handle_async_download] | XFAIL (NGHI LỖI: 'not-a-uuid' gây ValidationError thay vì xoá cache) | XFAIL |
