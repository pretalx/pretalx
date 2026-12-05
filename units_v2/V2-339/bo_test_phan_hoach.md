# V2-339 · `HtmlExportTriggerView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 339–344)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_339_HtmlExportTriggerView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.event.cache.get("schedule_export_cached_file")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
