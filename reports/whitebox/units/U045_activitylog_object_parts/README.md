# U045 · `activitylog_object_parts`

**Đã phủ đủ C2: 26/26 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/log.py`](../../../../src/pretalx/common/log.py) dòng 504–560 |
| Độ phức tạp Radon (CC) | 15 |
| CFG | N = 30 nút, E = 42 cạnh |
| V(G) = số quyết định + 1 | 13 + 1 = 14 (= E − N + 2 = 42 − 30 + 2) |
| Nhánh C2 | 26/26 |
| Số test case | 1 |
| File test | [`test_U045_activitylog_object_parts.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U045_activitylog_object_parts.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
504  def activitylog_object_parts(activitylog: ActivityLog):
505      url = ""
506      text = ""
507      link_text = ""
508      if isinstance(activitylog.content_object, Submission):
509          url = activitylog.content_object.orga_urls.base
510          link_text = escape(activitylog.content_object.title)
511          text = _submission_label_text(activitylog.content_object)
512      elif isinstance(activitylog.content_object, SubmissionComment):
513          url = (
514              activitylog.content_object.submission.orga_urls.comments
515              + f"#comment-{activitylog.content_object.pk}"
516          )
517          link_text = escape(activitylog.content_object.submission.title)
518          text = _submission_label_text(activitylog.content_object.submission)
519      elif isinstance(activitylog.content_object, Review):
520          url = activitylog.content_object.submission.orga_urls.reviews
521          link_text = escape(activitylog.content_object.submission.title)
522          text = _submission_label_text(activitylog.content_object.submission)
523      elif isinstance(activitylog.content_object, Question):
524          url = activitylog.content_object.urls.base
525          link_text = escape(activitylog.content_object.question)
526          text = _("Custom field")
527      elif isinstance(activitylog.content_object, AnswerOption):
528          url = activitylog.content_object.question.urls.base
529          link_text = escape(activitylog.content_object.question.question)
530          text = _("Custom field")
531      elif isinstance(activitylog.content_object, Answer):
532          if activitylog.content_object.submission:
533              url = activitylog.content_object.submission.orga_urls.base
534          else:
535              url = activitylog.content_object.question.urls.base
536          link_text = escape(activitylog.content_object.question.question)
537          text = _("Response to custom field")
538      elif isinstance(activitylog.content_object, CfP):
539          url = activitylog.content_object.urls.text
540          link_text = _("Call for Proposals")
541      elif isinstance(activitylog.content_object, MailTemplate):
542          url = activitylog.content_object.urls.base
543          text = _("Email template")
544          link_text = escape(activitylog.content_object.subject)
545      elif isinstance(activitylog.content_object, QueuedMail):
546          url = activitylog.content_object.urls.base
547          text = _("Email")
548          link_text = escape(activitylog.content_object.subject)
549      elif isinstance(activitylog.content_object, SpeakerProfile):
550          url = activitylog.content_object.orga_urls.base
551          text = _("Speaker")
552          link_text = escape(activitylog.content_object.get_display_name())
553      elif isinstance(activitylog.content_object, Event):
554          url = activitylog.content_object.orga_urls.base
555          text = _("Event")
556          link_text = escape(activitylog.content_object.name)
557      elif url := generic_object_url(activitylog.content_object):
558          link_text = escape(str(activitylog.content_object))
559      link_text = link_text or url
560      return text, url, link_text
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L505–508: if isinstance(activitylog.content_object, Submission)"}
  B2["L509–511: url = activitylog.content_obj… … text = _submission_label_text…"]
  B3{"L512: if isinstance(activitylog.content_object, SubmissionComment)"}
  B4["L513–518: url = ( … text = _submission_label_text…"]
  B5{"L519: if isinstance(activitylog.content_object, Review)"}
  B6["L520–522: url = activitylog.content_obj… … text = _submission_label_text…"]
  B7{"L523: if isinstance(activitylog.content_object, Question)"}
  B8["L524–526: url = activitylog.content_obj… … text = _(#quot;Custom field#q…"]
  B9{"L527: if isinstance(activitylog.content_object, AnswerOption)"}
  B10["L528–530: url = activitylog.content_obj… … text = _(#quot;Custom field#q…"]
  B11{"L531: if isinstance(activitylog.content_object, Answer)"}
  B12{"L532: if activitylog.content_object.submission"}
  B13["L533: url = activitylog.content_object.submission.orga_urls.base"]
  B14["L535: url = activitylog.content_object.question.urls.base"]
  B15["L536–537: link_text = escape(activitylo… … text = _(#quot;Response to cu…"]
  B16{"L538: if isinstance(activitylog.content_object, CfP)"}
  B17["L539–540: url = activitylog.content_obj… … link_text = _(#quot;Call for …"]
  B18{"L541: if isinstance(activitylog.content_object, MailTemplate)"}
  B19["L542–544: url = activitylog.content_obj… … link_text = escape(activitylo…"]
  B20{"L545: if isinstance(activitylog.content_object, QueuedMail)"}
  B21["L546–548: url = activitylog.content_obj… … link_text = escape(activitylo…"]
  B22{"L549: if isinstance(activitylog.content_object, SpeakerProfile)"}
  B23["L550–552: url = activitylog.content_obj… … link_text = escape(activitylo…"]
  B24{"L553: if isinstance(activitylog.content_object, Event)"}
  B25["L554–556: url = activitylog.content_obj… … link_text = escape(activitylo…"]
  B26{"L557: if (url := generic_object_url(activitylog.content_object))"}
  B27["L558: link_text = escape(str(activitylog.content_object))"]
  B28["L559–560: link_text = link_text or url … return text, url, link_text"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B28
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B28
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B28
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B28
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B28
  B11 -- Đúng --> B12
  B11 -- Sai --> B16
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B15
  B14 --> B15
  B15 --> B28
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> B28
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B28
  B20 -- Đúng --> B21
  B20 -- Sai --> B22
  B21 --> B28
  B22 -- Đúng --> B23
  B22 -- Sai --> B24
  B23 --> B28
  B24 -- Đúng --> B25
  B24 -- Sai --> B26
  B25 --> B28
  B26 -- Đúng --> B27
  B26 -- Sai --> B28
  B27 --> B28
  B28 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L508→L509 (Đúng) | U045-WB-01 |
| 2 | L508→L512 (Sai) | U045-WB-01 |
| 3 | L512→L513 (Đúng) | U045-WB-01 |
| 4 | L512→L519 (Sai) | U045-WB-01 |
| 5 | L519→L520 (Đúng) | U045-WB-01 |
| 6 | L519→L523 (Sai) | U045-WB-01 |
| 7 | L523→L524 (Đúng) | U045-WB-01 |
| 8 | L523→L527 (Sai) | U045-WB-01 |
| 9 | L527→L528 (Đúng) | U045-WB-01 |
| 10 | L527→L531 (Sai) | U045-WB-01 |
| 11 | L531→L532 (Đúng) | U045-WB-01 |
| 12 | L531→L538 (Sai) | U045-WB-01 |
| 13 | L532→L533 (Đúng) | U045-WB-01 |
| 14 | L532→L535 (Sai) | U045-WB-01 |
| 15 | L538→L539 (Đúng) | U045-WB-01 |
| 16 | L538→L541 (Sai) | U045-WB-01 |
| 17 | L541→L542 (Đúng) | U045-WB-01 |
| 18 | L541→L545 (Sai) | U045-WB-01 |
| 19 | L545→L546 (Đúng) | U045-WB-01 |
| 20 | L545→L549 (Sai) | U045-WB-01 |
| 21 | L549→L550 (Đúng) | U045-WB-01 |
| 22 | L549→L553 (Sai) | U045-WB-01 |
| 23 | L553→L554 (Đúng) | U045-WB-01 |
| 24 | L553→L557 (Sai) | U045-WB-01 |
| 25 | L557→L558 (Đúng) | U045-WB-01 |
| 26 | L557→L559 (Sai) | U045-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U045-WB-01 | Kịch bản dựng trong test: covers all model and fallback branches | assert log_mod.activitylog_object_parts(SimpleNamespace(content_object=EmptyStr())) == ( "", "/generic/1", "/generic/1", ); assert log_mod.activitylog_object_parts(SimpleNamespace(content_object="other")) == ( "", "", "", ); assert (str(text), url, str(link_text)) == expected | L508→L509 (Đúng); L508→L512 (Sai); L512→L513 (Đúng); L512→L519 (Sai); L519→L520 (Đúng); L519→L523 (Sai); L523→L524 (Đúng); L523→L527 (Sai); L527→L528 (Đúng); L527→L531 (Sai); L531→L532 (Đúng); L531→L538 (Sai); L532→L533 (Đúng); L532→L535 (Sai); L538→L539 (Đúng); L538→L541 (Sai); L541→L542 (Đúng); L541→L545 (Sai); L545→L546 (Đúng); L545→L549 (Sai); L549→L550 (Đúng); L549→L553 (Sai); L553→L554 (Đúng); L553→L557 (Sai); L557→L558 (Đúng); L557→L559 (Sai) | Pass |

Test tương ứng (pytest node id):

- U045-WB-01: `Unit/bo_test_c2/test_U045_activitylog_object_parts.py::test_activitylog_object_parts_covers_all_model_and_fallback_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
