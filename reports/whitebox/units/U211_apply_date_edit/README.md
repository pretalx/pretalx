# U211 · `apply_date_edit`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/domain/event.py`](../../../../src/pretalx/event/domain/event.py) dòng 361–391 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_event_domain_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_event_domain_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
361  def apply_date_edit(event, old_event):
362      """React to an organiser editing the event's start/end date.
363  
364      Only affects the WIP schedule. Drops slots at the tail end if the event
365      gets shorter.
366      """
367      if not event.wip_schedule.talks.filter(start__isnull=False).exists():
368          return
369      start_delta = event.date_from - old_event.date_from
370      end_delta = event.date_to - old_event.date_to
371      shortened = (event.date_to - event.date_from) < (
372          old_event.date_to - old_event.date_from
373      )
374  
375      if start_delta and end_delta:
376          # The event was moved, and we will move all talks with it.
377          _move_slots(event, start_delta)
378  
379      # Otherwise, the event got longer, no need to do anything.
380      # We *could* move all talks towards the new start date, but I'm
381      # not convinced that this is the actual use case.
382      # I think it's more likely that people add a new day to the start.
383      if shortened:
384          # The event was shortened, de-schedule all talks outside the range
385          event.wip_schedule.talks.filter(
386              Q(start__date__gt=event.date_to) | Q(start__date__lt=event.date_from)
387          ).update(start=None, end=None, room=None)
388          Availability.objects.filter(
389              Q(end__date__gt=event.date_to) | Q(start__date__lt=event.date_from),
390              event=event,
391          ).delete()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L367: if not event.wip_schedule.talks.filter(start__isnull=False)…"}
  B2["L368: return"]
  B3{"L369–375: if start_delta and end_delta"}
  B4["L377: _move_slots(event, start_delta)"]
  B5{"L383: if shortened"}
  B6["L385–388: event.wip_schedule.talks.filt… … Availability.objects.filter("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L367→L368 (Đúng) | U211-WB-03 |
| 2 | L367→L369 (Sai) | U211-WB-02, U211-WB-01 |
| 3 | L375→L377 (Đúng) | U211-WB-02 |
| 4 | L375→L383 (Sai) | U211-WB-01 |
| 5 | L383→L385 (Đúng) | U211-WB-02 |
| 6 | L383→thoát hàm (Sai) | U211-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U211-WB-01 | Kịch bản dựng trong test: extends without moving or deleting | assert moved == []; assert talks_qs.update_calls == [] | L367→L369 (Sai); L375→L383 (Sai); L383→thoát hàm (Sai) | Pass |
| U211-WB-02 | Kịch bản dựng trong test: moves slots and deschedules when shortened | assert moved == [(event, dt.timedelta(days=1))]; assert talks_qs.update_calls == [{"start": None, "end": None, "room": None}]; assert avail_qs.deleted is True | L367→L369 (Sai); L375→L377 (Đúng); L383→L385 (Đúng) | Pass |
| U211-WB-03 | Kịch bản dựng trong test: returns early when no scheduled talks | assert event_domain.apply_date_edit(event, old_event) is None | L367→L368 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U211-WB-01: `Unit/whitebox/test_event_domain_event_units.py::test_apply_date_edit_extends_without_moving_or_deleting`
- U211-WB-02: `Unit/whitebox/test_event_domain_event_units.py::test_apply_date_edit_moves_slots_and_deschedules_when_shortened`
- U211-WB-03: `Unit/whitebox/test_event_domain_event_units.py::test_apply_date_edit_returns_early_when_no_scheduled_talks`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
