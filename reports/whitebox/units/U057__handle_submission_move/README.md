# U057 · `_handle_submission_move`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/changes.py`](../../../../src/pretalx/schedule/domain/changes.py) dòng 246–286 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_schedule_domain_changes_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_changes_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
246  def _handle_submission_move(submission, old_slots, new_slots):
247      new = []
248      canceled = []
249      moved = []
250      all_old_slots = [
251          slot for slot in old_slots.values() if slot.submission_id == submission.pk
252      ]
253      all_new_slots = [
254          slot for slot in new_slots.values() if slot.submission_id == submission.pk
255      ]
256      old_sigs = {(slot.room_id, slot.start) for slot in all_old_slots}
257      new_sigs = {(slot.room_id, slot.start) for slot in all_new_slots}
258      old_slots_filtered = [
259          slot for slot in all_old_slots if (slot.room_id, slot.start) not in new_sigs
260      ]
261      new_slots_filtered = [
262          slot for slot in all_new_slots if (slot.room_id, slot.start) not in old_sigs
263      ]
264      diff = len(old_slots_filtered) - len(new_slots_filtered)
265  
266      if diff > 0:
267          canceled = old_slots_filtered[:diff]
268          old_slots_filtered = old_slots_filtered[diff:]
269      elif diff < 0:
270          diff = -diff
271          new = new_slots_filtered[:diff]
272          new_slots_filtered = new_slots_filtered[diff:]
273  
274      for old_slot, new_slot in zip(old_slots_filtered, new_slots_filtered, strict=True):
275          moved.append(
276              {
277                  "submission": new_slot.submission,
278                  "old_start": old_slot.local_start,
279                  "new_start": new_slot.local_start,
280                  "old_room": old_slot.room,
281                  "new_room": new_slot.room,
282                  "new_info": str(new_slot.room.speaker_info),
283                  "new_slot": new_slot,
284              }
285          )
286      return new, canceled, moved
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L247–266: if diff #gt; 0"}
  B2["L267–268: canceled = old_slots_filtered… … old_slots_filtered = old_slot…"]
  B3{"L269: if diff #lt; 0"}
  B4["L270–272: diff = -diff … new_slots_filtered = new_slot…"]
  B5{"L274: for (old_slot, new_slot) in zip(old_slots_filtered, new_slo…"}
  B6["L275: moved.append("]
  B7["L286: return new, canceled, moved"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B5
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B7
  B6 --> B5
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L266→L267 (Đúng) | U057-WB-01 |
| 2 | L266→L269 (Sai) | U057-WB-01 |
| 3 | L269→L270 (Đúng) | U057-WB-01 |
| 4 | L269→L274 (Sai) | U057-WB-01 |
| 5 | L274→L275 (lặp) | U057-WB-01 |
| 6 | L274→L286 (thoát vòng lặp) | U057-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U057-WB-01 | Kịch bản dựng trong test: diff positive negative and zero | assert new == []; assert canceled == [old_a]; assert len(moved) == 1; … (+7 assert) | L266→L267 (Đúng); L266→L269 (Sai); L269→L270 (Đúng); L269→L274 (Sai); L274→L275 (lặp); L274→L286 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U057-WB-01: `Unit/whitebox/test_schedule_domain_changes_units.py::test_handle_submission_move_diff_positive_negative_and_zero`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
