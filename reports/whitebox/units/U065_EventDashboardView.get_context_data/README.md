# U065 · `EventDashboardView.get_context_data`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/dashboard.py`](../../../../src/pretalx/orga/views/dashboard.py) dòng 314–466 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 16 nút, E = 21 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 21 − 16 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 4 |
| File test | [`test_U065_EventDashboardView_get_context_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U065_EventDashboardView_get_context_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
314      def get_context_data(self, **kwargs):
315          # Tiles can have priorities
316          # Priorities are meant to be between 0 and 100
317          # 0 is the first tile, the go-live tile
318          # 100+ is whatever can go to the very end
319          # actions should be between 10 and 30
320          # general stats start at 50
321          result = super().get_context_data(**kwargs)
322          event = self.request.event
323          _now = now()
324          today = _now.date()
325          can_change_settings = self.request.user.has_perm("event.update_event", event)
326          can_change_submissions = self.request.user.has_perm(
327              "submission.orga_update_submission", event
328          )
329          result["tiles"] = self.get_cfp_tiles(
330              _now, can_change_submissions=can_change_submissions
331          )
332          if today < event.date_from:
333              days = (event.date_from - today).days
334              result["tiles"].append(
335                  {
336                      "large": days,
337                      "small": ngettext_lazy(
338                          "day until event start", "days until event start", days
339                      ),
340                      "priority": 10,
341                  }
342              )
343          elif today > event.date_to:
344              days = (today - event.date_to).days
345              result["tiles"].append(
346                  {
347                      "large": days,
348                      "small": ngettext_lazy(
349                          "day since event end", "days since event end", days
350                      ),
351                      "priority": 80,
352                  }
353              )
354          elif event.date_to != event.date_from:
355              result["running_day"] = (today - event.date_from).days + 1
356              result["running_day_total"] = (event.date_to - event.date_from).days + 1
357  
358          talk_count = event.talks.count()
359          accepted_count = event.submissions.filter(
360              state=SubmissionStates.ACCEPTED
361          ).count()
362          confirmed_count = event.submissions.filter(
363              state=SubmissionStates.CONFIRMED
364          ).count()
365          rejected_submission_count = event.submissions.filter(
366              state=SubmissionStates.REJECTED
367          ).count()
368          submission_count = event.submissions.count()
369          pending_state_submissions = event.submissions.filter(
370              pending_state__isnull=False
371          ).count()
372          if talk_count or accepted_count:
373              result["tiles"].append(
374                  {
375                      # Don’t show 0 here for events that do not use the scheduling
376                      # component, instead show accepted + confirmed
377                      "large": talk_count or (accepted_count + confirmed_count),
378                      "small": ngettext_lazy("session", "sessions", talk_count),
379                      "url": event.orga_urls.submissions
380                      + f"?state={SubmissionStates.ACCEPTED}&state={SubmissionStates.CONFIRMED}",
381                      "priority": 55,
382                      "legend": [
383                          {
384                              "count": confirmed_count,
385                              "label": _("confirmed"),
386                              "color": "success",
387                              "url": event.orga_urls.submissions
388                              + f"?state={SubmissionStates.CONFIRMED}",
389                          },
390                          {
391                              "count": accepted_count,
392                              "label": _("unconfirmed"),
393                              "color": "danger" if accepted_count else "neutral",
394                              "url": event.orga_urls.submissions
395                              + f"?state={SubmissionStates.ACCEPTED}",
396                          },
397                      ],
398                  }
399              )
400          if submission_count:
401              result["tiles"].append(
402                  {
403                      "large": submission_count,
404                      "small": ngettext_lazy("proposal", "proposals", submission_count),
405                      "url": event.orga_urls.submissions,
406                      "priority": 60,
407                      "legend": [
408                          {
409                              "count": accepted_count + confirmed_count,
410                              "label": _("accepted"),
411                              "color": "success",
412                              "url": event.orga_urls.submissions
413                              + f"?state={SubmissionStates.ACCEPTED}&state={SubmissionStates.CONFIRMED}",
414                          },
415                          {
416                              "count": rejected_submission_count,
417                              "label": _("rejected"),
418                              "color": "neutral",
419                              "url": event.orga_urls.submissions
420                              + f"?state={SubmissionStates.REJECTED}",
421                          },
422                      ],
423                  }
424              )
425          speaker_count = event.speakers.count()
426          if speaker_count:
427              result["tiles"].append(
428                  {
429                      "large": speaker_count,
430                      "small": ngettext_lazy("speaker", "speakers", speaker_count),
431                      "url": event.orga_urls.speakers + "?role=speaker",
432                      "priority": 56,
433                  }
434              )
435          else:
436              submitter_count = submitters_for_event(event, include_bare=True).count()
437              result["tiles"].append(
438                  {
439                      "large": submitter_count,
440                      "small": ngettext_lazy("submitter", "submitters", submitter_count),
441                      "url": event.orga_urls.speakers,
442                      "priority": 60,
443                  }
444              )
445          count = event.queued_mails.filter(state=QueuedMailStates.SENT).count()
446          result["tiles"].append(
447              {
448                  "large": count,
449                  "small": ngettext_lazy("sent email", "sent emails", count),
450                  "url": event.orga_urls.sent_mails,
451                  "priority": 80,
452              }
453          )
454          result["tiles"] += self.get_review_tiles()
455          result["tiles"] += self.get_plugin_tiles()
456          result["tiles"].sort(key=lambda tile: tile.get("priority") or 100)
457          result["activation_blockers"] = (
458              activation_blockers(event, check=True, request=self.request)[0]
459              if can_change_settings and not event.is_public
460              else []
461          )
462          result["attention_items"] = self.get_attention_items(
463              can_change_settings,
464              {"pending": pending_state_submissions, "accepted": accepted_count},
465          )
466          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L321–332: if today #lt; event.date_from"}
  B2["L333–334: days = (event.date_from - tod… … result[#quot;tiles#quot;].app…"]
  B3{"L343: if today #gt; event.date_to"}
  B4["L344–345: days = (today - event.date_to… … result[#quot;tiles#quot;].app…"]
  B5{"L354: if event.date_to != event.date_from"}
  B6["L355–356: result[#quot;running_day#quot… … result[#quot;running_day_tota…"]
  B7{"L358–372: if talk_count or accepted_count"}
  B8["L373: result[#quot;tiles#quot;].append("]
  B9{"L400: if submission_count"}
  B10["L401: result[#quot;tiles#quot;].append("]
  B11{"L425–426: if speaker_count"}
  B12["L427: result[#quot;tiles#quot;].append("]
  B13["L436–437: submitter_count = submitters_… … result[#quot;tiles#quot;].app…"]
  B14["L445–466: count = event.queued_mails.fi… … return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B7
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B14
  B13 --> B14
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L332→L333 (Đúng) | U065-WB-02 |
| 2 | L332→L343 (Sai) | U065-WB-04, U065-WB-01, U065-WB-03 |
| 3 | L343→L344 (Đúng) | U065-WB-03 |
| 4 | L343→L354 (Sai) | U065-WB-04, U065-WB-01 |
| 5 | L354→L355 (Đúng) | U065-WB-01 |
| 6 | L354→L358 (Sai) | U065-WB-04 |
| 7 | L372→L373 (Đúng) | U065-WB-02, U065-WB-04, U065-WB-01 |
| 8 | L372→L400 (Sai) | U065-WB-03 |
| 9 | L400→L401 (Đúng) | U065-WB-02 |
| 10 | L400→L425 (Sai) | U065-WB-04, U065-WB-01, U065-WB-03 |
| 11 | L426→L427 (Đúng) | U065-WB-02 |
| 12 | L426→L436 (Sai) | U065-WB-04, U065-WB-01, U065-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U065-WB-01 | date_from=datetime.date(2025, 5, 10); date_to=datetime.date(2025, 5, 12) | expect_running=True ¦ assert ctx["running_day"] == 2; assert ctx["running_day_total"] == 3; assert "running_day" not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| U065-WB-02 | Kịch bản dựng trong test: dashboard get context data before event with talks and speakers | assert ctx["activation_blockers"] == ["blocker-1"]; assert ctx["attention_items"] == ["att"]; assert any(t["large"] == 5 and t["priority"] == 10 for t in ctx["tiles"]); … (+1 assert) | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) | Pass |
| U065-WB-03 | Kịch bản dựng trong test: dashboard get context data after event no talks no submissions | assert ctx["activation_blockers"] == []; assert any(t["large"] == 3 and t["priority"] == 80 for t in ctx["tiles"]); assert any(t["large"] == 7 and t["priority"] == 60 for t in ctx["tiles"]) | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| U065-WB-04 | date_from=datetime.date(2025, 5, 11); date_to=datetime.date(2025, 5, 11) | expect_running=False ¦ assert ctx["running_day"] == 2; assert ctx["running_day_total"] == 3; assert "running_day" not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |

Test tương ứng (pytest node id):

- U065-WB-01: `Unit/bo_test_c2/test_U065_EventDashboardView_get_context_data.py::test_dashboard_get_context_data_during_event[date_from0-date_to0-True]`
- U065-WB-02: `Unit/bo_test_c2/test_U065_EventDashboardView_get_context_data.py::test_dashboard_get_context_data_before_event_with_talks_and_speakers`
- U065-WB-03: `Unit/bo_test_c2/test_U065_EventDashboardView_get_context_data.py::test_dashboard_get_context_data_after_event_no_talks_no_submissions`
- U065-WB-04: `Unit/bo_test_c2/test_U065_EventDashboardView_get_context_data.py::test_dashboard_get_context_data_during_event[date_from1-date_to1-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
