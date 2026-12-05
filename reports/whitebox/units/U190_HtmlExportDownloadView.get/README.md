# U190 · `HtmlExportDownloadView.get`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/exports.py`](../../../../src/pretalx/orga/views/exports.py) dòng 368–376 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_U190_HtmlExportDownloadView_get.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
368      def get(self, request, event):
369          if "async_id" not in request.GET and "cached_file" not in request.GET:
370              cached_file_id = request.event.cache.get("schedule_export_cached_file")
371              if cached_file_id:
372                  cached_file = CachedFile.objects.filter(id=cached_file_id).first()
373                  if cached_file and cached_file.file:
374                      return self._serve_cached_file(request, cached_file)
375                  request.event.cache.delete("schedule_export_cached_file")
376          return self.handle_async_download(request)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L369: if 'async_id' not in request.GET and 'cached_file' not in r…"}
  B2{"L370–371: if cached_file_id"}
  B3{"L372–373: if cached_file and cached_file.file"}
  B4["L374: return self._serve_cached_file(request, cached_file)"]
  B5["L375: request.event.cache.delete(#quot;schedule_export_cached_file#quot;)"]
  B6["L376: return self.handle_async_download(request)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 -- Đúng --> B3
  B2 -- Sai --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> B6
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L369→L370 (Đúng) | U190-WB-02, U190-WB-04, U190-WB-01 |
| 2 | L369→L376 (Sai) | U190-WB-03 |
| 3 | L371→L372 (Đúng) | U190-WB-02, U190-WB-01 |
| 4 | L371→L376 (Sai) | U190-WB-04 |
| 5 | L373→L374 (Đúng) | U190-WB-02 |
| 6 | L373→L375 (Sai) | U190-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U190-WB-01 | cached_file=None | assert result == "async-download"; assert cache_ops == [ ("get", "schedule_export_cached_file"), ("delete", "schedule_export_cached_file"), ] | L369→L370 (Đúng); L371→L372 (Đúng); L373→L375 (Sai) | Pass |
| U190-WB-02 | Kịch bản dựng trong test: html export download view get serves existing cached file | assert result == ("served", cached_file); assert cache_ops == [("get", "schedule_export_cached_file")] | L369→L370 (Đúng); L371→L372 (Đúng); L373→L374 (Đúng) | Pass |
| U190-WB-03 | query_params={'async_id': '1'} | assert result == "async-download"; assert cache_ops == [] | L369→L376 (Sai) | Pass |
| U190-WB-04 | Kịch bản dựng trong test: html export download view get without cached id calls async download | assert result == "async-download"; assert cache_ops == [("get", "schedule_export_cached_file")] | L369→L370 (Đúng); L371→L376 (Sai) | Pass |

Test tương ứng (pytest node id):

- U190-WB-01: `Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_deletes_stale_cache_and_falls_back[None]`
- U190-WB-02: `Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_serves_existing_cached_file`
- U190-WB-03: `Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_skips_cache_for_async_or_cached_params[query_params0]`
- U190-WB-04: `Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_without_cached_id_calls_async_download`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
