# Kiểm thử Hộp đen hợp nhất — V2-339 (`HtmlExportTriggerView.post`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_339_HtmlExportTriggerView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.event.cache.get("schedule_export_cached_file") | P1: có ID file cache (truthy, vd "cached-123"); P2: không có key (None) hoặc chuỗi rỗng "" (falsy) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-339-BB-01` | Phân hoạch | cached_file_id: P1 (truthy) | cache.get("schedule_export_cached_file") trả "cached-123", stub CachedFile.objects.filter, orga_urls.html_export_download = "/orga/event/e/schedule/export/html/download/" | view.post(request, event="e") | Gọi CachedFile.objects.filter(id="cached-123").delete(), gọi cache.delete("schedule_export_cached_file"), trả về HttpResponseRedirect (302) tới "/orga/event/e/schedule/export/html/download/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-339-BB-02` | Phân hoạch | cached_file_id: P2 (None) | cache.get("schedule_export_cached_file") trả None, stub CachedFile.objects.filter | view.post(request, event="e") | Không gọi CachedFile.objects.filter và không gọi cache.delete, trả về HttpResponseRedirect (302) tới html_export_download | Đúng như kết quả mong đợi | **Pass** |
| `V2-339-BB-03` | Phân hoạch | cached_file_id: P2 ("") | cache.get("schedule_export_cached_file") trả "", stub CachedFile.objects.filter | view.post(request, event="e") | Không gọi CachedFile.objects.filter và không gọi cache.delete, trả về HttpResponseRedirect (302) tới html_export_download | Đúng như kết quả mong đợi | **Pass** |
