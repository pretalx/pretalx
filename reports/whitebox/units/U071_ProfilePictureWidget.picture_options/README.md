# U071 · `ProfilePictureWidget.picture_options`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/widgets.py`](../../../../src/pretalx/common/forms/widgets.py) dòng 700–745 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 2 |
| File test | [`test_U071_ProfilePictureWidget_picture_options.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U071_ProfilePictureWidget_picture_options.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
699      @cached_property
700      def picture_options(self):
701          current = None
702          if self.current_picture and self.current_picture.has_avatar:
703              current = {
704                  "pk": self.current_picture.pk,
705                  "url": self.current_picture.avatar.url,
706                  "thumbnail_url": self.current_picture.get_avatar_url(
707                      thumbnail="default"
708                  )
709                  or self.current_picture.avatar.url,
710              }
711  
712          other_pictures = []
713          if self.user and not self.upload_only:
714              with scopes_disabled():
715                  pictures = (
716                      ProfilePicture.objects.filter(user=self.user)
717                      .filter(avatar__gt="")
718                      .annotate(event_count=Count("speakers__event", distinct=True))
719                      .select_related("user")
720                      .prefetch_related("speakers__event")
721                      .order_by("-updated")
722                  )
723                  for pic in pictures:
724                      is_current = (
725                          self.current_picture and pic.pk == self.current_picture.pk
726                      )
727                      event_count = pic.event_count
728                      if event_count == 1:
729                          first_speaker = next(iter(pic.speakers.all()), None)
730                          label = str(first_speaker.event.name) if first_speaker else ""
731                      elif event_count > 1:
732                          label = _("{count} events").format(count=event_count)
733                      else:
734                          label = ""
735                      other_pictures.append(
736                          {
737                              "pk": pic.pk,
738                              "url": pic.avatar.url,
739                              "thumbnail_url": pic.get_avatar_url(thumbnail="default")
740                              or pic.avatar.url,
741                              "label": label,
742                              "is_current": is_current,
743                          }
744                      )
745          return {"current_picture": current, "other_pictures": other_pictures}
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L701–702: if self.current_picture and self.current_picture.has_avatar"}
  B2["L703: current = {"]
  B3{"L712–713: if self.user and (not self.upload_only)"}
  B4["L714–715: with scopes_disabled(): … pictures = ("]
  B5{"L723: for pic in pictures"}
  B6{"L724–728: if event_count == 1"}
  B7["L729–730: first_speaker = next(iter(pic… … label = str(first_speaker.eve…"]
  B8{"L731: if event_count #gt; 1"}
  B9["L732: label = _(#quot;{count} events#quot;).format(count=event_count)"]
  B10["L734: label = #quot;#quot;"]
  B11["L735: other_pictures.append("]
  B12["L745: return {#quot;current_picture#quot;: current, #quot;other_pictures#quot;: other…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B12
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B12
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B11
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B11
  B10 --> B11
  B11 --> B5
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L702→L703 (Đúng) | U071-WB-02, U071-WB-01 |
| 2 | L702→L712 (Sai) | U071-WB-02 |
| 3 | L713→L714 (Đúng) | U071-WB-01 |
| 4 | L713→L745 (Sai) | U071-WB-02 |
| 5 | L723→L724 (lặp) | U071-WB-01 |
| 6 | L723→L745 (thoát vòng lặp) | U071-WB-01 |
| 7 | L728→L729 (Đúng) | U071-WB-01 |
| 8 | L728→L731 (Sai) | U071-WB-01 |
| 9 | L731→L732 (Đúng) | U071-WB-01 |
| 10 | L731→L734 (Sai) | U071-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U071-WB-01 | Kịch bản dựng trong test: profile picture widget picture options lists other pictures | assert options["current_picture"] == { "pk": 1, "url": "/1.webp", "thumbnail_url": "/1-thumb.webp", }; assert options["other_pictures"] == [ { "pk": 1, "url": "/1.webp", "thumbnail_url": "/1-thumb.webp", "label": "Conf A", "is_current": True, }, { "pk": 2, "url": "/2.webp", "thumbnail_url": "/2.web… | L702→L703 (Đúng); L713→L714 (Đúng); L723→L724 (lặp); L723→L745 (thoát vòng lặp); L728→L729 (Đúng); L728→L731 (Sai); L731→L732 (Đúng); L731→L734 (Sai) | Pass |
| U071-WB-02 | Kịch bản dựng trong test: profile picture widget picture options without user or upload only | assert widget.picture_options == {"current_picture": None, "other_pictures": []}; assert widget_upload_only.picture_options == { "current_picture": {"pk": 2, "url": "/b.webp", "thumbnail_url": "/b.webp"}, "other_pictures": [], } | L702→L703 (Đúng); L702→L712 (Sai); L713→L745 (Sai) | Pass |

Test tương ứng (pytest node id):

- U071-WB-01: `Unit/bo_test_c2/test_U071_ProfilePictureWidget_picture_options.py::test_profile_picture_widget_picture_options_lists_other_pictures`
- U071-WB-02: `Unit/bo_test_c2/test_U071_ProfilePictureWidget_picture_options.py::test_profile_picture_widget_picture_options_without_user_or_upload_only`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
