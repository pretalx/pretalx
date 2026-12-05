# Bộ kiểm thử Hộp đen hợp nhất — V2-339 (`HtmlExportTriggerView.post`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_339_HtmlExportTriggerView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.event.cache.get("schedule_export_cached_file")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.event.cache.get("schedule_export_cached_file")` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có ID file cache (truthy, vd "cached-123"); P2: không có key (None) hoặc chuỗi rỗng "" (falsy) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-339-BB-01` | Phân hoạch | cached_file_id: P1 (truthy) | cache.get("schedule_export_cached_file") trả "cached-123", stub CachedFile.objects.filter, orga_urls.html_export_download = "/orga/event/e/schedule/export/html/download/" | view.post(request, event="e") | Gọi CachedFile.objects.filter(id="cached-123").delete(), gọi cache.delete("schedule_export_cached_file"), trả về HttpResponseRedirect (302) tới "/orga/event/e/schedule/export/html/download/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-339-BB-02` | Phân hoạch | cached_file_id: P2 (None) | cache.get("schedule_export_cached_file") trả None, stub CachedFile.objects.filter | view.post(request, event="e") | Không gọi CachedFile.objects.filter và không gọi cache.delete, trả về HttpResponseRedirect (302) tới html_export_download | Đúng như kết quả mong đợi | **Pass** |
| `V2-339-BB-03` | Phân hoạch | cached_file_id: P2 ("") | cache.get("schedule_export_cached_file") trả "", stub CachedFile.objects.filter | view.post(request, event="e") | Không gọi CachedFile.objects.filter và không gọi cache.delete, trả về HttpResponseRedirect (302) tới html_export_download | Đúng như kết quả mong đợi | **Pass** |
