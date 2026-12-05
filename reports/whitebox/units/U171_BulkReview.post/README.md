# U171 · `BulkReview.post`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 342–375 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 16 nút, E = 21 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 21 − 16 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 6 |
| File test | [`test_orga_views_review_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_review_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
341      @transaction.atomic
342      def post(self, request, *args, **kwargs):
343          submission_code = request.POST.get("_submission", "")
344          submission = self.submissions.filter(code=submission_code).first()
345          if not submission:
346              if is_htmx(request):
347                  return HttpResponse(status=404)
348              messages.error(request, phrases.base.error_saving_changes)
349              return redirect(request.path)
350  
351          instance = (
352              request.event.reviews.filter(user=request.user, submission=submission)
353              .prefetch_related("scores", "scores__category")
354              .first()
355          )
356          form = self._build_form(submission, instance=instance, bind_data=True)
357  
358          if form.is_valid():
359              if form.has_changed():
360                  form.save()
361              if not is_htmx(request):
362                  messages.success(request, phrases.base.saved)
363                  return redirect(request.path)
364              row = self._build_row(submission, form, state="saved")
365          else:
366              if not is_htmx(request):
367                  messages.error(request, phrases.base.error_saving_changes)
368                  return redirect(request.path)
369              row = self._build_row(submission, form, state="error")
370  
371          return render(
372              request,
373              "orga/review/bulk.html#bulk-review-row",
374              {"row": row, "can_view_speakers": self.can_view_speakers},
375          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L343–345: if not submission"}
  B2{"L346: if is_htmx(request)"}
  B3["L347: return HttpResponse(status=404)"]
  B4["L348–349: messages.error(request, phras… … return redirect(request.path)"]
  B5{"L351–358: if form.is_valid()"}
  B6{"L359: if form.has_changed()"}
  B7["L360: form.save()"]
  B8{"L361: if not is_htmx(request)"}
  B9["L362–363: messages.success(request, phr… … return redirect(request.path)"]
  B10["L364: row = self._build_row(submission, form, state=#quot;saved#quot;)"]
  B11{"L366: if not is_htmx(request)"}
  B12["L367–368: messages.error(request, phras… … return redirect(request.path)"]
  B13["L369: row = self._build_row(submission, form, state=#quot;error#quot;)"]
  B14["L371: return render("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B5
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B11
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 --> B14
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> EXIT
  B13 --> B14
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L345→L346 (Đúng) | U171-WB-03, U171-WB-04 |
| 2 | L345→L351 (Sai) | U171-WB-05, U171-WB-01, U171-WB-06, U171-WB-02 |
| 3 | L346→L347 (Đúng) | U171-WB-03 |
| 4 | L346→L348 (Sai) | U171-WB-04 |
| 5 | L358→L359 (Đúng) | U171-WB-05, U171-WB-06, U171-WB-02 |
| 6 | L358→L366 (Sai) | U171-WB-01 |
| 7 | L359→L360 (Đúng) | U171-WB-05 |
| 8 | L359→L361 (Sai) | U171-WB-06, U171-WB-02 |
| 9 | L361→L362 (Đúng) | U171-WB-06 |
| 10 | L361→L364 (Sai) | U171-WB-05, U171-WB-02 |
| 11 | L366→L367 (Đúng) | U171-WB-01 |
| 12 | L366→L369 (Sai) | U171-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U171-WB-01 | Kịch bản dựng trong test: bulk review post invalid htmx and non htmx | assert view_htmx.post(req_htmx) == "err-row"; assert rendered[0]["row"]["state"] == "error"; assert len(error_msgs) == 1; … (+1 assert) | L345→L351 (Sai); L358→L366 (Sai); L366→L367 (Đúng); L366→L369 (Sai) | Pass |
| U171-WB-02 | has_changed=False | assert result == "htmx-row"; assert saved == ([True] if has_changed else []); assert rendered[0][1]["row"]["state"] == "saved" | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L364 (Sai) | Pass |
| U171-WB-03 | Kịch bản dựng trong test: bulk review post missing submission htmx | assert response.status_code == 404 | L345→L346 (Đúng); L346→L347 (Đúng) | Pass |
| U171-WB-04 | Kịch bản dựng trong test: bulk review post missing submission non htmx | assert len(error_msgs) == 1; assert response.status_code == 302; assert response.url == "/orga/review/bulk/" | L345→L346 (Đúng); L346→L348 (Sai) | Pass |
| U171-WB-05 | has_changed=True | assert result == "htmx-row"; assert saved == ([True] if has_changed else []); assert rendered[0][1]["row"]["state"] == "saved" | L345→L351 (Sai); L358→L359 (Đúng); L359→L360 (Đúng); L361→L364 (Sai) | Pass |
| U171-WB-06 | Kịch bản dựng trong test: bulk review post valid non htmx | assert len(success_msgs) == 1; assert response.status_code == 302 | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L362 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U171-WB-01: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_review_post_invalid_htmx_and_non_htmx`
- U171-WB-02: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_review_post_valid_htmx[False]`
- U171-WB-03: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_review_post_missing_submission_htmx`
- U171-WB-04: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_review_post_missing_submission_non_htmx`
- U171-WB-05: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_review_post_valid_htmx[True]`
- U171-WB-06: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_review_post_valid_non_htmx`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
