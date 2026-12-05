# U122 · `serialize_slot`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/schedule.py`](../../../../src/pretalx/orga/views/schedule.py) dòng 243–277 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_orga_views_schedule_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_schedule_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
243  def serialize_slot(slot, warnings=None):
244      base_data = serialize_break(slot)
245      if slot.submission:
246          submission_data = {
247              "id": slot.pk,
248              "title": str(slot.submission.title),
249              "speakers": [
250                  {"name": speaker.get_display_name()}
251                  for speaker in slot.submission.sorted_speakers
252              ],
253              "submission_type": str(slot.submission.submission_type.name),
254              "track": (
255                  {
256                      "name": str(slot.submission.track.name),
257                      "color": slot.submission.track.color,
258                  }
259                  if slot.submission.track
260                  else None
261              ),
262              "state": slot.submission.state,
263              "description": str(slot.submission.description),
264              "abstract": str(slot.submission.abstract),
265              "notes": slot.submission.notes,
266              "duration": slot.submission.duration
267              or slot.submission.submission_type.default_duration,
268              "content_locale": slot.submission.content_locale,
269              "do_not_record": slot.submission.do_not_record,
270              "room": slot.room.pk if slot.room else None,
271              "start": slot.local_start.isoformat() if slot.start else None,
272              "end": slot.local_end.isoformat() if slot.end else None,
273              "url": slot.submission.orga_urls.base,
274              "warnings": warnings or [],
275          }
276          return {**base_data, **submission_data}
277      return base_data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L244–245: if slot.submission"}
  B2["L246–276: submission_data = { … return {**base_data, **submis…"]
  B3["L277: return base_data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L245→L246 (Đúng) | U122-WB-01 |
| 2 | L245→L277 (Sai) | U122-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U122-WB-01 | Kịch bản dựng trong test: with submission full fields | assert result["base"] is True; assert result["id"] == 11; assert result["speakers"] == [{"name": "Ada"}]; … (+6 assert) | L245→L246 (Đúng) | Pass |
| U122-WB-02 | Kịch bản dựng trong test: without submission | assert result == {"id": 5, "break": True} | L245→L277 (Sai) | Pass |

Test tương ứng (pytest node id):

- U122-WB-01: `Unit/whitebox/test_orga_views_schedule_units.py::test_serialize_slot_with_submission_full_fields`
- U122-WB-02: `Unit/whitebox/test_orga_views_schedule_units.py::test_serialize_slot_without_submission`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
