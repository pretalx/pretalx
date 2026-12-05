# U217 · `ScheduleAvailabilities.get`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 8/8 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/schedule.py`](../../../../src/pretalx/orga/views/schedule.py) dòng 358–371 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U217_ScheduleAvailabilities_get.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U217_ScheduleAvailabilities_get.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
358      def get(self, request, event):
359          # Serializing by hand because it's faster and we don't need
360          # IDs or allDay
361          rooms = {
362              room.pk: [av.serialize(full=False) for av in room.full_availability]
363              for room in request.event.rooms.visible().prefetch_related("availabilities")
364          }
365          talks = {
366              talk_id: [av.serialize(full=False) for av in avails]
367              for talk_id, avails in merged_speaker_availabilities(
368                  request.event.wip_schedule
369              ).items()
370          }
371          return JsonResponse({"talks": talks, "rooms": rooms})
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L361–371: rooms = { … return JsonResponse({#quot;ta…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for av in room.full_availability` (L362) | vòng lặp for | lặp: U217-WB-01 | thoát: U217-WB-01 |
| 2 | `for room in request.event.rooms.visible().prefetch_related("availabilities")` (L363) | vòng lặp for | lặp: U217-WB-01 | thoát: U217-WB-01 |
| 3 | `for av in avails` (L366) | vòng lặp for | lặp: U217-WB-01 | thoát: U217-WB-01 |
| 4 | `for talk_id, avails in merged_speaker_availabilities( request.event.wip_schedule ).items()` (L367) | vòng lặp for | lặp: U217-WB-01 | thoát: U217-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U217-WB-01 | Kịch bản dựng trong test: schedule availabilities get serializes rooms and talks | assert response.status_code == 200; assert rooms_query.prefetch_args == ("availabilities",); assert json.loads(response.content) == { "talks": {"101": [{"full": False, "t": 2}]}, "rooms": {"4": [{"full": False, "r": 1}]}, } | for av in room.full_availability = lặp; for av in room.full_availability = thoát; for room in request.event.rooms.visible().prefetc… = lặp; for room in request.event.rooms.visible().prefetc… = thoát; for av in avails = lặp; for av in avails = thoát; for talk_id, avails in merged_speaker_availabilit… = lặp; for talk_id, avails in merged_speaker_availabilit… = thoát | Pass |

Test tương ứng (pytest node id):

- U217-WB-01: `Unit/bo_test_c2/test_U217_ScheduleAvailabilities_get.py::test_schedule_availabilities_get_serializes_rooms_and_talks`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
