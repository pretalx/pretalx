# U063 · `AsyncFileDownloadMixin._check_task_status`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/mixins.py`](../../../../src/pretalx/common/views/mixins.py) dòng 587–630 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 18 nút, E = 24 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 24 − 18 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 4 |
| File test | [`test_U063_AsyncFileDownloadMixin__check_task_status.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
587      def _check_task_status(self, request, async_id):
588          result = self._get_async_result(async_id)
589          is_ready = result.ready()
590          is_successful = result.successful() if is_ready else False
591  
592          cached_file = None
593          if is_ready and is_successful:
594              if result.result:
595                  try:
596                      cached_file = CachedFile.objects.filter(id=result.result).first()
597                  except (ValueError, ValidationError):
598                      cached_file = None
599              is_successful = (
600                  cached_file is not None
601                  and bool(cached_file.file)
602                  and cached_file.allowed_for_session(request, self.async_download_salt)
603              )
604  
605          context = {"async_id": async_id, **self.get_async_download_context()}
606  
607          if request.headers.get("HX-Request"):
608              if is_ready:
609                  if is_successful:
610                      context["download_url"] = (
611                          f"{request.path}?cached_file={result.result}"
612                      )
613                      return render(
614                          request, "orga/includes/async_download.html#success", context
615                      )
616                  context["back_url"] = self.get_error_redirect_url()
617                  return render(
618                      request, "orga/includes/async_download.html#error", context
619                  )
620              return render(
621                  request, "orga/includes/async_download.html#waiting-spinner", context
622              )
623  
624          if is_ready:
625              if is_successful:
626                  return self._serve_cached_file(request, cached_file)
627              messages.error(request, _("Export failed. Please try again."))
628              return redirect(self.get_error_redirect_url())
629  
630          return render(request, self.get_async_waiting_template(), context)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L588–593: if is_ready and is_successful"}
  B2{"L594: if result.result"}
  B3["L595–596: try: … cached_file = CachedFile.obje…"]
  B4["L597–598: except (ValueError, Validatio… … cached_file = None"]
  B5["L599: is_successful = ("]
  B6{"L605–607: if request.headers.get('HX-Request')"}
  B7{"L608: if is_ready"}
  B8{"L609: if is_successful"}
  B9["L610–613: context[#quot;download_url#qu… … return render("]
  B10["L616–617: context[#quot;back_url#quot;]… … return render("]
  B11["L620: return render("]
  B12{"L624: if is_ready"}
  B13{"L625: if is_successful"}
  B14["L626: return self._serve_cached_file(request, cached_file)"]
  B15["L627–628: messages.error(request, _(#qu… … return redirect(self.get_erro…"]
  B16["L630: return render(request, self.get_async_waiting_template(), c…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 -- Đúng --> B3
  B2 -- Sai --> B5
  B3 --> B5
  B4 --> B5
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B12
  B7 -- Đúng --> B8
  B7 -- Sai --> B11
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 --> EXIT
  B11 --> EXIT
  B12 -- Đúng --> B13
  B12 -- Sai --> B16
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> EXIT
  B15 --> EXIT
  B16 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L593→L594 (Đúng) | U063-WB-02, U063-WB-01, U063-WB-04 |
| 2 | L593→L605 (Sai) | U063-WB-01, U063-WB-03 |
| 3 | L594→L595 (Đúng) | U063-WB-01, U063-WB-04 |
| 4 | L594→L599 (Sai) | U063-WB-02 |
| 5 | L607→L608 (Đúng) | U063-WB-02, U063-WB-03, U063-WB-04 |
| 6 | L607→L624 (Sai) | U063-WB-01 |
| 7 | L608→L609 (Đúng) | U063-WB-02, U063-WB-04 |
| 8 | L608→L620 (Sai) | U063-WB-03 |
| 9 | L609→L610 (Đúng) | U063-WB-04 |
| 10 | L609→L616 (Sai) | U063-WB-02 |
| 11 | L624→L625 (Đúng) | U063-WB-01 |
| 12 | L624→L630 (Sai) | U063-WB-01 |
| 13 | L625→L626 (Đúng) | U063-WB-01 |
| 14 | L625→L627 (Sai) | U063-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U063-WB-01 | Kịch bản dựng trong test: non htmx branches | assert view._check_task_status(request, "t1").content == b"file-ok"; assert resp_err.status_code == 302; assert resp_err.url == "/error-redirect/"; … (+2 assert) | L593→L594 (Đúng); L593→L605 (Sai); L594→L595 (Đúng); L607→L624 (Sai); L624→L625 (Đúng); L624→L630 (Sai); L625→L626 (Đúng); L625→L627 (Sai) | Pass |
| U063-WB-02 | ready=True; successful=True; task_result=None; cf_result=None; cf_error=None | expected_tpl='orga/includes/async_download.html#error' ¦ assert response.status_code == 200; assert rendered[0][0] == expected_tpl | L593→L594 (Đúng); L594→L599 (Sai); L607→L608 (Đúng); L608→L609 (Đúng); L609→L616 (Sai) | Pass |
| U063-WB-03 | ready=False; successful=False; task_result=None; cf_result=None; cf_error=None | expected_tpl='orga/includes/async_download.html#waiting-spinner' ¦ assert response.status_code == 200; assert rendered[0][0] == expected_tpl | L593→L605 (Sai); L607→L608 (Đúng); L608→L620 (Sai) | Pass |
| U063-WB-04 | ready=True; successful=True; task_result='cf-1'; cf_result=namespace(file=True, allowed_for_session=<function <lambda> at 0x000002592FE4F2…; cf_error=None | expected_tpl='orga/includes/async_download.html#success' ¦ assert response.status_code == 200; assert rendered[0][0] == expected_tpl | L593→L594 (Đúng); L594→L595 (Đúng); L607→L608 (Đúng); L608→L609 (Đúng); L609→L610 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U063-WB-01: `Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_non_htmx_branches`
- U063-WB-02: `Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_htmx_branches[True-True-None-None-None-orga/includes/async_download.html#error]`
- U063-WB-03: `Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_htmx_branches[False-False-None-None-None-orga/includes/async_download.html#waiting-spinner]`
- U063-WB-04: `Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_htmx_branches[True-True-cf-1-cf_result0-None-orga/includes/async_download.html#success]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
