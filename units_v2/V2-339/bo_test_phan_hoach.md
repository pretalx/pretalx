# V2-339 · `HtmlExportTriggerView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 339–344)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_339_HtmlExportTriggerView_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.event.cache.get("schedule_export_cached_file")` | P1: có ID file cache (truthy, vd `"cached-123"`); P2: không có key (`None`) hoặc chuỗi rỗng `""` (falsy) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-339-BB-01 | `cached_file_id`: P1 (truthy) | `cache.get("schedule_export_cached_file")` trả `"cached-123"`, stub `CachedFile.objects.filter`, `orga_urls.html_export_download = "/orga/event/e/schedule/export/html/download/"` | `view.post(request, event="e")` | Gọi `CachedFile.objects.filter(id="cached-123").delete()`, gọi `cache.delete("schedule_export_cached_file")`, trả về `HttpResponseRedirect` (302) tới `"/orga/event/e/schedule/export/html/download/"` | Đúng như kết quả mong đợi | Pass |
| V2-339-BB-02 | `cached_file_id`: P2 (`None`) | `cache.get("schedule_export_cached_file")` trả `None`, stub `CachedFile.objects.filter` | `view.post(request, event="e")` | Không gọi `CachedFile.objects.filter` và không gọi `cache.delete`, trả về `HttpResponseRedirect` (302) tới `html_export_download` | Đúng như kết quả mong đợi | Pass |
| V2-339-BB-03 | `cached_file_id`: P2 (`""`) | `cache.get("schedule_export_cached_file")` trả `""`, stub `CachedFile.objects.filter` | `view.post(request, event="e")` | Không gọi `CachedFile.objects.filter` và không gọi `cache.delete`, trả về `HttpResponseRedirect` (302) tới `html_export_download` | Đúng như kết quả mong đợi | Pass |
