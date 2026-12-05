# U144 · `TalkUpdate.patch`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/schedule.py`](../../../../src/pretalx/orga/views/schedule.py) dòng 385–415 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 5 |
| File test | [`test_orga_views_schedule_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_schedule_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
385      def patch(self, request, event, pk):
386          talk = self.get_object()
387          data = json.loads(request.body.decode())
388          if data.get("start"):
389              pk = data.get("room") or getattr(talk.room, "pk", None)
390              room = request.event.rooms.visible().filter(pk=pk).first()
391              if not room:
392                  return JsonResponse({"error": "Room unavailable."}, status=400)
393              move_slot(
394                  talk,
395                  dt.datetime.fromisoformat(data["start"]),
396                  room=room,
397                  end=dt.datetime.fromisoformat(data["end"]) if data.get("end") else None,
398                  duration=int(data["duration"]) if data.get("duration") else None,
399              )
400              if not talk.submission:
401                  new_description = LazyI18nString(data.get("title", ""))
402                  if str(new_description):
403                      talk.description = new_description
404                      talk.save(update_fields=["description", "updated"])
405              talk = self.get_object()
406          else:
407              unschedule_slot(talk)
408  
409          with_speakers = self.request.event.cfp.request_availabilities
410          warnings = get_talk_warnings(talk.schedule, talk, with_speakers=with_speakers)
411          task_update_unreleased_schedule_changes.apply_async(
412              kwargs={"event": request.event.slug}
413          )
414  
415          return JsonResponse(serialize_slot(talk, warnings=warnings))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L386–388: if data.get('start')"}
  B2{"L389–391: if not room"}
  B3["L392: return JsonResponse({#quot;error#quot;: #quot;Room unavailable.#quot;}, status=…"]
  B4{"L393–400: if not talk.submission"}
  B5{"L401–402: if str(new_description)"}
  B6["L403–404: talk.description = new_descri… … talk.save(update_fields=[#quo…"]
  B7["L405: talk = self.get_object()"]
  B8["L407: unschedule_slot(talk)"]
  B9["L409–415: with_speakers = self.request.… … return JsonResponse(serialize…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B8
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 --> B9
  B8 --> B9
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L388→L389 (Đúng) | U144-WB-04, U144-WB-03, U144-WB-02, U144-WB-01 |
| 2 | L388→L407 (Sai) | U144-WB-05 |
| 3 | L391→L392 (Đúng) | U144-WB-04 |
| 4 | L391→L393 (Sai) | U144-WB-03, U144-WB-02, U144-WB-01 |
| 5 | L400→L401 (Đúng) | U144-WB-02, U144-WB-01 |
| 6 | L400→L405 (Sai) | U144-WB-03 |
| 7 | L402→L403 (Đúng) | U144-WB-02 |
| 8 | L402→L405 (Sai) | U144-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U144-WB-01 | Kịch bản dựng trong test: talk update patch moves break skips empty description | assert response.status_code == 200; assert talk.description == "Keep"; assert saved == [] | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) | Pass |
| U144-WB-02 | Kịch bản dựng trong test: talk update patch moves break updates nonempty description | assert response.status_code == 200; assert len(moved) == 1; assert str(talk.description) == "Lunch"; … (+2 assert) | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) | Pass |
| U144-WB-03 | Kịch bản dựng trong test: talk update patch moves submission without touching description | assert response.status_code == 200; assert json.loads(response.content) == {"id": 3} | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) | Pass |
| U144-WB-04 | Kịch bản dựng trong test: talk update patch returns 400 when room missing | assert response.status_code == 400; assert json.loads(response.content) == {"error": "Room unavailable."} | L388→L389 (Đúng); L391→L392 (Đúng) | Pass |
| U144-WB-05 | Kịch bản dựng trong test: talk update patch unschedules when start missing | assert response.status_code == 200; assert unscheduled == [talk] | L388→L407 (Sai) | Pass |

Test tương ứng (pytest node id):

- U144-WB-01: `Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_moves_break_skips_empty_description`
- U144-WB-02: `Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_moves_break_updates_nonempty_description`
- U144-WB-03: `Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_moves_submission_without_touching_description`
- U144-WB-04: `Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_returns_400_when_room_missing`
- U144-WB-05: `Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_unschedules_when_start_missing`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
