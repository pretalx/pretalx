# U163 · `AsyncFileDownloadMixin.handle_async_download`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/mixins.py`](../../../../src/pretalx/common/views/mixins.py) dòng 548–566 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 11 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 13 − 11 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_U163_AsyncFileDownloadMixin_handle_async_download.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
548      def handle_async_download(self, request):
549          cached_file_id = request.GET.get("cached_file")
550          if cached_file_id:
551              try:
552                  cached_file = CachedFile.objects.filter(id=cached_file_id).first()
553              except (ValueError, ValidationError):
554                  cached_file = None
555              if (
556                  cached_file
557                  and cached_file.file
558                  and cached_file.allowed_for_session(request, self.async_download_salt)
559              ):
560                  return self._serve_cached_file(request, cached_file)
561              messages.error(request, _("Export file not found. Please try again."))
562              return redirect(self.get_error_redirect_url())
563          async_id = request.GET.get("async_id")
564          if async_id:
565              return self._check_task_status(request, async_id)
566          return self.start_async_download(request)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L549–550: if cached_file_id"}
  B2["L551–552: try: … cached_file = CachedFile.obje…"]
  B3["L553–554: except (ValueError, Validatio… … cached_file = None"]
  B4{"L555: if cached_file and cached_file.file and cached_file.allowed…"}
  B5["L560: return self._serve_cached_file(request, cached_file)"]
  B6["L561–562: messages.error(request, _(#qu… … return redirect(self.get_erro…"]
  B7{"L563–564: if async_id"}
  B8["L565: return self._check_task_status(request, async_id)"]
  B9["L566: return self.start_async_download(request)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B7
  B2 --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L550→L551 (Đúng) | U163-WB-03, U163-WB-02 |
| 2 | L550→L563 (Sai) | U163-WB-01 |
| 3 | L555→L560 (Đúng) | U163-WB-03 |
| 4 | L555→L561 (Sai) | U163-WB-02 |
| 5 | L564→L565 (Đúng) | U163-WB-01 |
| 6 | L564→L566 (Sai) | U163-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U163-WB-01 | Kịch bản dựng trong test: dispatches to check status and start | assert ( view.handle_async_download(RequestFactory().get("/export/?async_id=task-1")) == "checked:task-1" ); assert view.handle_async_download(RequestFactory().get("/export/")) == "started" | L550→L563 (Sai); L564→L565 (Đúng); L564→L566 (Sai) | Pass |
| U163-WB-02 | first_result=None; error=None | assert response.status_code == 302; assert response.url == "/error-redirect/"; assert len(error_calls) == 1 | L550→L551 (Đúng); L555→L561 (Sai) | Pass |
| U163-WB-03 | Kịch bản dựng trong test: serves valid cached file | assert response.status_code == 200; assert response.content == b"served" | L550→L551 (Đúng); L555→L560 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U163-WB-01: `Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py::test_handle_async_download_dispatches_to_check_status_and_start`
- U163-WB-02: `Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py::test_handle_async_download_invalid_or_disallowed_cached_file_redirects[None-None]`
- U163-WB-03: `Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py::test_handle_async_download_serves_valid_cached_file`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
