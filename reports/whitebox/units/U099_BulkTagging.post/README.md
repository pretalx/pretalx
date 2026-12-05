# U099 · `BulkTagging.post`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 409–450 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 19 nút, E = 25 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 25 − 19 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 5 |
| File test | [`test_orga_views_review_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_review_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
408      @transaction.atomic
409      def post(self, request, *args, **kwargs):
410          if not self.tag_form.is_valid():
411              messages.error(request, phrases.base.error_saving_changes)
412              return self.get(request, *args, **kwargs)
413  
414          tags = self.tag_form.cleaned_data["tags"]
415          action = self.tag_form.cleaned_data["action"]
416          submission_codes = [
417              key.removeprefix("s-")
418              for key, value in request.POST.items()
419              if key.startswith("s-") and value == "on"
420          ]
421  
422          if not submission_codes:
423              messages.warning(request, _("No proposals were selected."))
424              return self.get(request, *args, **kwargs)
425  
426          submissions = self.submissions.filter(code__in=submission_codes)
427          count = 0
428          for submission in submissions:
429              if action == "add":
430                  submission.tags.add(*tags)
431              else:
432                  submission.tags.remove(*tags)
433              count += 1
434  
435          if count:
436              if action == "add":
437                  messages.success(
438                      request, _("Added tags to {count} proposals.").format(count=count)
439                  )
440              else:
441                  messages.success(
442                      request,
443                      _("Removed tags from {count} proposals.").format(count=count),
444                  )
445  
446          # Redirect to next_url if available, otherwise stay on page
447          next_url = get_next_url(request)
448          if next_url:
449              return redirect(next_url)
450          return self.get(request, *args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L410: if not self.tag_form.is_valid()"}
  B2["L411–412: messages.error(request, phras… … return self.get(request, *arg…"]
  B3{"L414–422: if not submission_codes"}
  B4["L423–424: messages.warning(request, _(#… … return self.get(request, *arg…"]
  B5["L426–427: submissions = self.submission… … count = 0"]
  B6{"L428: for submission in submissions"}
  B7{"L429: if action == 'add'"}
  B8["L430: submission.tags.add(*tags)"]
  B9["L432: submission.tags.remove(*tags)"]
  B10["L433: count += 1"]
  B11{"L435: if count"}
  B12{"L436: if action == 'add'"}
  B13["L437: messages.success("]
  B14["L441: messages.success("]
  B15{"L447–448: if next_url"}
  B16["L449: return redirect(next_url)"]
  B17["L450: return self.get(request, *args, **kwargs)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B11
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 --> B6
  B11 -- Đúng --> B12
  B11 -- Sai --> B15
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B15
  B14 --> B15
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> EXIT
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L410→L411 (Đúng) | U099-WB-03 |
| 2 | L410→L414 (Sai) | U099-WB-02, U099-WB-01, U099-WB-05, U099-WB-04 |
| 3 | L422→L423 (Đúng) | U099-WB-04 |
| 4 | L422→L426 (Sai) | U099-WB-02, U099-WB-01, U099-WB-05 |
| 5 | L428→L429 (lặp) | U099-WB-02, U099-WB-01 |
| 6 | L428→L435 (thoát vòng lặp) | U099-WB-02, U099-WB-01, U099-WB-05 |
| 7 | L429→L430 (Đúng) | U099-WB-01 |
| 8 | L429→L432 (Sai) | U099-WB-02 |
| 9 | L435→L436 (Đúng) | U099-WB-02, U099-WB-01 |
| 10 | L435→L447 (Sai) | U099-WB-05 |
| 11 | L436→L437 (Đúng) | U099-WB-01 |
| 12 | L436→L441 (Sai) | U099-WB-02 |
| 13 | L448→L449 (Đúng) | U099-WB-01 |
| 14 | L448→L450 (Sai) | U099-WB-02, U099-WB-05 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U099-WB-01 | action='add' | assert added == ["t1"]; assert "Added tags to 1 proposals." in success_msgs[0]; assert result.status_code == 302; … (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) | Pass |
| U099-WB-02 | action='remove' | assert added == ["t1"]; assert "Added tags to 1 proposals." in success_msgs[0]; assert result.status_code == 302; … (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) | Pass |
| U099-WB-03 | Kịch bản dựng trong test: bulk tagging post invalid form | assert view.post(request) == "get-invalid"; assert len(error_msgs) == 1 | L410→L411 (Đúng) | Pass |
| U099-WB-04 | Kịch bản dựng trong test: bulk tagging post no submissions selected | assert view.post(request) == "get-empty"; assert len(warning_msgs) == 1 | L410→L414 (Sai); L422→L423 (Đúng) | Pass |
| U099-WB-05 | Kịch bản dựng trong test: bulk tagging post zero matching submissions | assert view.post(request) == "get-zero"; assert success_msgs == [] | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) | Pass |

Test tương ứng (pytest node id):

- U099-WB-01: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_applies_tags_and_redirects_or_renders[add]`
- U099-WB-02: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_applies_tags_and_redirects_or_renders[remove]`
- U099-WB-03: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_invalid_form`
- U099-WB-04: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_no_submissions_selected`
- U099-WB-05: `Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_zero_matching_submissions`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
