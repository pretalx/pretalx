# U172 · `TalkList.post`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/schedule.py`](../../../../src/pretalx/orga/views/schedule.py) dòng 311–338 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_orga_views_schedule_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_schedule_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
311      def post(self, request, event):
312          data = json.loads(request.body.decode())
313          start = (
314              dt.datetime.fromisoformat(data.get("start"))
315              if data.get("start")
316              else request.event.datetime_from
317          )
318          end = dt.datetime.fromisoformat(data["end"]) if data.get("end") else None
319          duration = int(data["duration"]) if data.get("duration") else None
320          room = data.get("room")
321          room = room.get("id") if isinstance(room, dict) else room
322          if room:
323              room = request.event.rooms.visible().filter(pk=room).first()
324          if not room:
325              return JsonResponse({"error": "Room unavailable."}, status=400)
326          slot = create_slot(
327              schedule=request.event.wip_schedule,
328              room=room,
329              slot_type=data.get("slot_type", "break"),
330              start=start,
331              end=end,
332              duration=duration,
333              description=LazyI18nString(data.get("title")),
334          )
335          task_update_unreleased_schedule_changes.apply_async(
336              kwargs={"event": request.event.slug}
337          )
338          return JsonResponse(serialize_break(slot))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L312–322: if room"}
  B2["L323: room = request.event.rooms.visible().filter(pk=room).first()"]
  B3{"L324: if not room"}
  B4["L325: return JsonResponse({#quot;error#quot;: #quot;Room unavailable.#quot;}, status=…"]
  B5["L326–338: slot = create_slot( … return JsonResponse(serialize…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L322→L323 (Đúng) | U172-WB-01 |
| 2 | L322→L324 (Sai) | U172-WB-02 |
| 3 | L324→L325 (Đúng) | U172-WB-02 |
| 4 | L324→L326 (Sai) | U172-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U172-WB-01 | Kịch bản dựng trong test: talk list post creates slot with dict room and explicit times | assert response.status_code == 200; assert json.loads(response.content) == {"id": 55}; assert rooms_query.filter_kwargs == {"pk": 7}; … (+3 assert) | L322→L323 (Đúng); L324→L326 (Sai) | Pass |
| U172-WB-02 | payload={'room': None} | assert response.status_code == 400; assert json.loads(response.content) == {"error": "Room unavailable."} | L322→L324 (Sai); L324→L325 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U172-WB-01: `Unit/whitebox/test_orga_views_schedule_units.py::test_talk_list_post_creates_slot_with_dict_room_and_explicit_times`
- U172-WB-02: `Unit/whitebox/test_orga_views_schedule_units.py::test_talk_list_post_returns_400_when_room_unavailable[payload0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
