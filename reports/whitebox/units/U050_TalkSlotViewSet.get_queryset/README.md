# U050 · `TalkSlotViewSet.get_queryset`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/schedule.py`](../../../../src/pretalx/api/views/schedule.py) dòng 312–379 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 24 nút, E = 32 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 32 − 24 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 4 |
| File test | [`test_U050_TalkSlotViewSet_get_queryset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
312      def get_queryset(self):
313          if not self.event:
314              return self.queryset
315  
316          if self.is_orga:
317              queryset = TalkSlot.objects.filter(schedule__event=self.event)
318          else:
319              queryset = public_talk_slots(self.event)
320          queryset = queryset.select_related("room", "schedule")
321          expand = self.request.query_params.get("expand", "")
322          submission_expanded = any(
323              f.strip() == "submission" or f.strip().startswith("submission.")
324              for f in expand.split(",")
325          )
326          if self.action == "list":
327              submission_qs = Submission.objects.all()
328              if not submission_expanded:
329                  submission_qs = submission_qs.only(
330                      "code", "duration", "submission_type", "event"
331                  )
332              else:
333                  submission_qs = submission_qs.select_related(
334                      "event", "submission_type", "track"
335                  )
336              queryset = queryset.prefetch_related(
337                  Prefetch("submission", queryset=submission_qs),
338                  "submission__event",
339                  "schedule__event",
340              )
341          else:
342              queryset = queryset.select_related(
343                  "submission",
344                  "submission__event",
345                  "submission__submission_type",
346                  "submission__track",
347                  "schedule__event",
348              )
349  
350          if submission_expanded:
351              queryset = queryset.prefetch_related(
352                  sorted_speakers_prefetch("submission__"),
353                  "submission__tags",
354                  "submission__resources",
355              )
356          if fields := self.check_expanded_fields(
357              "submission.track", "submission.submission_type"
358          ):
359              fields = [f.replace(".", "__") for f in fields]
360              if self.action == "list":
361                  queryset = queryset.prefetch_related(*fields)
362              else:
363                  queryset = queryset.select_related(*fields)
364  
365          if self.action != "list":
366              return queryset
367  
368          # In the list view, fall back to filtering by current schedule if there is no
369          # other filter present.
370          # If there is no current schedule, that means an empty response.
371          filter_params = self.filterset_class.get_fields().keys()
372          is_any_filter_active = any(
373              param in self.request.query_params for param in filter_params
374          )
375  
376          if not is_any_filter_active:
377              queryset = queryset.filter(schedule=self.event.current_schedule)
378  
379          return queryset
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L313: if not self.event"}
  B2["L314: return self.queryset"]
  B3{"L316: if self.is_orga"}
  B4["L317: queryset = TalkSlot.objects.filter(schedule__event=self.eve…"]
  B5["L319: queryset = public_talk_slots(self.event)"]
  B6{"L320–326: if self.action == 'list'"}
  B7{"L327–328: if not submission_expanded"}
  B8["L329: submission_qs = submission_qs.only("]
  B9["L333: submission_qs = submission_qs.select_related("]
  B10["L336: queryset = queryset.prefetch_related("]
  B11["L342: queryset = queryset.select_related("]
  B12{"L350: if submission_expanded"}
  B13["L351: queryset = queryset.prefetch_related("]
  B14{"L356: if (fields := self.check_expanded_fields('submission.track'…"}
  B15{"L359–360: if self.action == 'list'"}
  B16["L361: queryset = queryset.prefetch_related(*fields)"]
  B17["L363: queryset = queryset.select_related(*fields)"]
  B18{"L365: if self.action != 'list'"}
  B19["L366: return queryset"]
  B20{"L371–376: if not is_any_filter_active"}
  B21["L377: queryset = queryset.filter(schedule=self.event.current_sche…"]
  B22["L379: return queryset"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B11
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B18
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B18
  B17 --> B18
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> EXIT
  B20 -- Đúng --> B21
  B20 -- Sai --> B22
  B21 --> B22
  B22 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L313→L314 (Đúng) | U050-WB-04 |
| 2 | L313→L316 (Sai) | U050-WB-01, U050-WB-02, U050-WB-03 |
| 3 | L316→L317 (Đúng) | U050-WB-01 |
| 4 | L316→L319 (Sai) | U050-WB-02, U050-WB-03 |
| 5 | L326→L327 (Đúng) | U050-WB-01, U050-WB-02 |
| 6 | L326→L342 (Sai) | U050-WB-03 |
| 7 | L328→L329 (Đúng) | U050-WB-02 |
| 8 | L328→L333 (Sai) | U050-WB-01 |
| 9 | L350→L351 (Đúng) | U050-WB-01, U050-WB-03 |
| 10 | L350→L356 (Sai) | U050-WB-02 |
| 11 | L356→L359 (Đúng) | U050-WB-01, U050-WB-03 |
| 12 | L356→L365 (Sai) | U050-WB-02 |
| 13 | L360→L361 (Đúng) | U050-WB-01 |
| 14 | L360→L363 (Sai) | U050-WB-03 |
| 15 | L365→L366 (Đúng) | U050-WB-03 |
| 16 | L365→L371 (Sai) | U050-WB-01, U050-WB-02 |
| 17 | L376→L377 (Đúng) | U050-WB-02 |
| 18 | L376→L379 (Sai) | U050-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U050-WB-01 | Kịch bản dựng trong test: talk slot get queryset list orga expanded with active filter | assert result is query; assert query.filter_kwargs == {"schedule__event": view.event}; assert submission_query.select_related_calls == [ ("event", "submission_type", "track") ]; … (+2 assert) | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) | Pass |
| U050-WB-02 | Kịch bản dựng trong test: talk slot get queryset list public unexpanded filters current schedule | assert result is query; assert submission_query.only_args == ("code", "duration", "submission_type", "event"); assert query.filter_kwargs == {"schedule": current_schedule} | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) | Pass |
| U050-WB-03 | Kịch bản dựng trong test: talk slot get queryset retrieve expanded | assert result is query; assert ( "submission", "submission__event", "submission__submission_type", "submission__track", "schedule__event", ) in query.select_related_calls; assert ("submission__track",) in query.select_related_calls; … (+1 assert) | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) | Pass |
| U050-WB-04 | Kịch bản dựng trong test: talk slot get queryset returns default without event | assert view.get_queryset() is sentinel_qs | L313→L314 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U050-WB-01: `Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_list_orga_expanded_with_active_filter`
- U050-WB-02: `Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_list_public_unexpanded_filters_current_schedule`
- U050-WB-03: `Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_retrieve_expanded`
- U050-WB-04: `Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_returns_default_without_event`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
